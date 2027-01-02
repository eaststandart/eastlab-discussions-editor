#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  comment_editor_dispatcher.py
@about   Диспетчер очереди JSON-запросов Редактора дискуссий.
@purpose Последовательно переносит запросы из _input в _output, отправляет repository_dispatch и ожидает подтверждения обработки.
@author  EastLab
@version 1.0.0
"""

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import requests


OWNER = "eaststandart"
SITE_REPOSITORY = "eaststandart.github.io"
EDITOR_REPOSITORY = "eastlab-discussions-editor"
BRANCH = "main"
INPUT_DIR = Path("_input")
OUTPUT_DIR = Path("_output")
DISPATCH_URL = (
    f"https://api.github.com/repos/{OWNER}/{SITE_REPOSITORY}/dispatches"
)
OUTPUT_API_URL = (
    f"https://api.github.com/repos/{OWNER}/{EDITOR_REPOSITORY}/contents/_output"
)
EVENT_TYPE = "editor-notify"
CHECK_INTERVAL_SECONDS = 60
MAX_OUTPUT_WAIT_SECONDS = 3600
REQUEST_PATTERN = re.compile(
    r"^request-(replacer|editor)-(preview|replace|mapper|read-comment|format)-"
    r"(?:(\d+)-)?(?:(\d+)-)?(\d+)-([A-Za-z0-9-]+)\.json$"
)

MODE_GROUPS = {
    "preview": "replacer",
    "replace": "replacer",
    "mapper": "replacer",
    "read-comment": "editor",
    "format": "editor",
}


class DispatcherError(Exception):
    """Ошибка безопасной обработки запроса очереди."""


def run_command(command):
    return subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
    )


def sync_repository():
    print("[comment_editor_dispatcher] Синхронизация локального репозитория с origin/main.")
    try:
        run_command(["git", "fetch", "origin", BRANCH])
        run_command(["git", "pull", "--rebase", "origin", BRANCH])
    except subprocess.CalledProcessError as error:
        details = error.stderr.strip() or error.stdout.strip()
        print(f"[comment_editor_dispatcher] Ошибка синхронизации Git: {details}", file=sys.stderr)
        return False
    return True


def list_requests():
    requests_found = []
    for path in INPUT_DIR.iterdir():
        match = REQUEST_PATTERN.fullmatch(path.name)
        if path.is_file() and match:
            requests_found.append((int(match.group(5)), path.name))
    return sorted(requests_found, key=lambda item: (item[0], item[1]))


def load_request(filename, filename_timestamp):
    path = INPUT_DIR / filename
    try:
        with path.open("r", encoding="utf-8") as file:
            request = json.load(file)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise DispatcherError(f"Не удалось прочитать {path}: {error}") from error

    if not isinstance(request, dict):
        raise DispatcherError(f"{path} должен содержать JSON-объект.")

    timestamp = request.get("timestamp")
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise DispatcherError(f"{path}: timestamp должен быть целым числом.")
    if timestamp != filename_timestamp:
        raise DispatcherError(
            f"{path}: timestamp в имени файла не совпадает с timestamp JSON-запроса."
        )

    teacher = request.get("teacher")
    if not isinstance(teacher, str) or not re.fullmatch(r"[A-Za-z0-9-]+", teacher):
        raise DispatcherError(f"{path}: teacher должен содержать GitHub login.")

    group = request.get("group")
    mode = request.get("mode")
    if not isinstance(group, str) or not isinstance(mode, str):
        raise DispatcherError(f"{path}: group и mode должны быть строками.")
    expected_group = MODE_GROUPS.get(mode)
    if expected_group is None:
        raise DispatcherError(f"{path}: неподдерживаемый режим {mode!r}.")
    if group != expected_group:
        raise DispatcherError(
            f"{path}: mode {mode!r} относится к группе {expected_group!r}, "
            f"а не к группе {group!r}."
        )

    parameters = request.get("parameters", {})
    if not isinstance(parameters, dict):
        raise DispatcherError(f"{path}: parameters должен быть JSON-объектом.")

    filename_match = REQUEST_PATTERN.fullmatch(filename)
    filename_group = filename_match.group(1)
    filename_mode = filename_match.group(2)
    filename_discussion = filename_match.group(3)
    filename_comment = filename_match.group(4)
    filename_teacher = filename_match.group(6)
    if filename_group != group or filename_mode != mode or filename_teacher != teacher:
        raise DispatcherError(
            f"{path}: группа и режим в имени файла не совпадают с параметрами JSON-запроса."
        )
    filename_identifiers = [
        value
        for value in (filename_discussion, filename_comment)
        if value is not None
    ]
    if mode == "read-comment":
        expected_identifiers = [
            str(parameters.get("discussion_number", "")),
            str(parameters.get("comment_id", "")),
        ]
        if not all(expected_identifiers):
            raise DispatcherError(
                f"{path}: для read-comment обязательны номер Discussion и ID комментария."
            )
    elif mode == "mapper":
        expected_identifiers = (
            [str(parameters["discussion_number"])]
            if parameters.get("discussion_number") not in (None, "")
            else []
        )
    elif group == "replacer":
        expected_identifiers = [
            str(parameters[key])
            for key in ("discussion_number", "comment_id")
            if parameters.get(key) not in (None, "")
        ]
    elif mode == "format":
        scope = parameters.get("scope", "targets")
        if scope not in ("targets", "custom"):
            raise DispatcherError(f"{path}: для format параметр scope должен быть targets или custom.")
        discussion_number = parameters.get("discussion_number")
        comment_id = parameters.get("comment_id")
        if comment_id not in (None, "") and discussion_number in (None, ""):
            raise DispatcherError(f"{path}: укажите номер обсуждения.")
        if scope == "targets" and (
            discussion_number not in (None, "") or comment_id not in (None, "")
        ):
            raise DispatcherError(f"{path}: для scope=targets поля идентификаторов должны быть пустыми.")
        expected_identifiers = (
            [str(value) for value in (discussion_number, comment_id) if value not in (None, "")]
            if scope == "custom" else []
        )
    else:
        expected_identifiers = []

    if filename_identifiers != expected_identifiers:
        raise DispatcherError(
            f"{path}: идентификаторы в имени файла не совпадают с заполненными параметрами JSON-запроса."
        )

    return request


def commit_and_push_request(filename):
    source = INPUT_DIR / filename
    destination = OUTPUT_DIR / filename
    if destination.exists():
        raise DispatcherError(
            f"Не удалось перенести {filename}: файл назначения уже существует в _output."
        )

    run_command(["git", "mv", str(source), str(destination)])
    run_command(["git", "config", "user.name", "github-actions[bot]"])
    run_command([
        "git", "config", "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com",
    ])
    run_command(["git", "commit", "-m", f"Comment Editor {filename} в _output"])

    for attempt in range(1, 6):
        try:
            run_command(["git", "fetch", "origin", BRANCH])
            run_command(["git", "rebase", f"origin/{BRANCH}"])
            run_command(["git", "push", "origin", f"HEAD:{BRANCH}"])
            return
        except subprocess.CalledProcessError as error:
            details = error.stderr.strip() or error.stdout.strip()
            print(
                f"[comment_editor_dispatcher] Ошибка отправки запроса в GitHub (попытка {attempt}/5): {details}",
                file=sys.stderr,
            )
            subprocess.run(
                ["git", "rebase", "--abort"],
                check=False,
                capture_output=True,
                text=True,
            )
            if attempt == 5:
                raise DispatcherError(
                    "Не удалось передать запрос после пяти попыток."
                ) from error
            if not sync_repository():
                raise DispatcherError("Не удалось синхронизировать репозиторий после ошибки отправки.")


def github_headers(token):
    return {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "Cache-Control": "no-cache, no-store, must-revalidate",
        "Pragma": "no-cache",
    }


def notify_site(token, filename, request):
    payload = {
        "event_type": EVENT_TYPE,
        "client_payload": {
            "request_file": filename,
            "request": request,
        },
    }
    try:
        response = requests.post(
            DISPATCH_URL,
            json=payload,
            headers=github_headers(token),
            timeout=30,
        )
    except requests.RequestException as error:
        print(f"[comment_editor_dispatcher] Ошибка отправки repository_dispatch: {error}")
        return False

    if response.status_code != 204:
        print(
            "[comment_editor_dispatcher] Сигнал repository_dispatch не принят: "
            f"HTTP {response.status_code} {response.text[:500]}"
        )
        return False

    print(f"[comment_editor_dispatcher] Сигнал {EVENT_TYPE} отправлен для {filename}.")
    return True


def output_request_files(token):
    try:
        response = requests.get(
            OUTPUT_API_URL,
            headers=github_headers(token),
            params={"ref": BRANCH},
            timeout=30,
        )
    except requests.RequestException as error:
        print(f"[comment_editor_dispatcher] Не удалось проверить _output: {error}")
        return None

    if response.status_code == 404:
        return []
    if response.status_code != 200:
        print(
            "[comment_editor_dispatcher] GitHub API вернул "
            f"HTTP {response.status_code}: {response.text[:500]}"
        )
        return None

    try:
        contents = response.json()
    except ValueError:
        print("[comment_editor_dispatcher] GitHub API вернул некорректный JSON.")
        return None

    if not isinstance(contents, list):
        print("[comment_editor_dispatcher] Неожиданный ответ при проверке _output.")
        return None

    return sorted(
        item.get("name", "")
        for item in contents
        if isinstance(item, dict)
        and item.get("type") == "file"
        and item.get("name") != ".gitkeep"
    )


def wait_until_output_empty(token):
    started = time.monotonic()
    check_number = 0

    while True:
        elapsed = int(time.monotonic() - started)
        if elapsed >= MAX_OUTPUT_WAIT_SECONDS:
            print("[comment_editor_dispatcher] Превышено максимальное время ожидания очистки _output (3600 секунд).")
            return False

        check_number += 1
        files = output_request_files(token)
        if files == []:
            print("[comment_editor_dispatcher] Каталог _output пуст. Запрос завершён.")
            return True
        if files is not None:
            print(
                f"[comment_editor_dispatcher] Проверка №{check_number}: "
                f"ожидание удаления файлов из _output: {files}"
            )
        else:
            print(f"[comment_editor_dispatcher] Проверка №{check_number}: статус недоступен; повторная проверка.")

        remaining = MAX_OUTPUT_WAIT_SECONDS - int(time.monotonic() - started)
        time.sleep(min(CHECK_INTERVAL_SECONDS, max(1, remaining)))


def run_queue():
    if not INPUT_DIR.is_dir() or not OUTPUT_DIR.is_dir():
        raise DispatcherError("Не найдена директория _input или _output.")

    token = os.environ.get("MY_FINE_TOKEN", "").strip()
    if not token:
        raise DispatcherError("Переменная MY_FINE_TOKEN не настроена.")

    print("[comment_editor_dispatcher] Запуск диспетчера очереди.")
    print("[comment_editor_dispatcher] Проверка каталогов _input и _output и токена доступа завершена.")
    cycle = 0
    while True:
        cycle += 1
        print(f"[comment_editor_dispatcher] Цикл обработки очереди №{cycle}.")

        if not sync_repository():
            raise DispatcherError("Не удалось синхронизировать репозиторий.")
        print("[comment_editor_dispatcher] Состояние локального репозитория обновлено.")

        pending = list_requests()
        if not pending:
            print("[comment_editor_dispatcher] В _input нет новых JSON-запросов. Очередь обработана.")
            return

        timestamp, filename = pending[0]
        request = load_request(filename, timestamp)
        print(
            f"[comment_editor_dispatcher] Запрос проверен: файл={filename}; "
            f"teacher={request['teacher']}; группа={request['group']}; "
            f"режим={request['mode']}."
        )

        if any(path.is_file() and path.name != ".gitkeep" for path in OUTPUT_DIR.iterdir()):
            print("[comment_editor_dispatcher] В _output уже есть файл очереди. Ожидаю его завершения.")
            if not wait_until_output_empty(token):
                return
            if not sync_repository():
                raise DispatcherError("Не удалось синхронизировать репозиторий после очистки _output.")
            continue

        print(f"[comment_editor_dispatcher] Выбран самый ранний запрос: {filename}.")
        commit_and_push_request(filename)
        print(f"[comment_editor_dispatcher] Запрос {filename} перенесён из _input в _output.")

        if not notify_site(token, filename, request):
            print(
                "[comment_editor_dispatcher] Предупреждение: сигнал сайту не отправлен. "
                "Запрос остаётся в _output и не будет удалён."
            )

        if not wait_until_output_empty(token):
            print("[comment_editor_dispatcher] Обработка остановлена: запрос остаётся в _output.")
            return

        print(f"[comment_editor_dispatcher] Запрос {filename} обработан на стороне сайта.")
        if not sync_repository():
            raise DispatcherError("Не удалось синхронизировать репозиторий после завершения запроса.")


if __name__ == "__main__":
    try:
        run_queue()
    except DispatcherError as error:
        print(f"[comment_editor_dispatcher] Ошибка обработки очереди: {error}", file=sys.stderr)
        raise SystemExit(1)
