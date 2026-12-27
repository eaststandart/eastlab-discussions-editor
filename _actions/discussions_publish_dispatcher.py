#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Диспетчер очереди публикации подготовленных комментариев Editor."""

import os
import re
import subprocess
import sys
import time
from pathlib import Path

import requests

from discussions_analyzer import DiscussionsAnalyzerError, move_ready_manifest, parse_frontmatter
from discussions_processor import DiscussionsProcessorError, process_prepublication
from discussions_editor_dispatcher import output_request_files, wait_until_output_empty

OWNER = "eaststandart"
SITE_REPOSITORY = "eaststandart.github.io"
REPOSITORY = "eastlab-discussions-editor"
BRANCH = "main"
DISPATCH_URL = f"https://api.github.com/repos/{OWNER}/{SITE_REPOSITORY}/dispatches"
OUTPUT_URL = f"https://api.github.com/repos/{OWNER}/{REPOSITORY}/contents/_output"
OUTPUT_DIR = Path("_output")
MANIFEST_RE = re.compile(r"^discussion-\\d+-\\d+-([A-Za-z0-9-]+)\\.md$")
EVENT_TYPE = "editor-publish-notify"
CHECK_INTERVAL_SECONDS = 60
MAX_OUTPUT_WAIT_SECONDS = 3600


class PublishQueueError(Exception):
    """Ошибка обработки очереди публикации."""


def run_command(command):
    return subprocess.run(command, check=True, capture_output=True, text=True)


def sync_repository():
    print("[discussions_publish_dispatcher] Синхронизация origin/main.")
    try:
        run_command(["git", "fetch", "origin", BRANCH])
        run_command(["git", "pull", "--rebase", "origin", BRANCH])
        return True
    except subprocess.CalledProcessError as error:
        detail = error.stderr.strip() or error.stdout.strip()
        print(f"[discussions_publish_dispatcher] Ошибка синхронизации: {detail}", file=sys.stderr)
        return False


def commit_and_push(paths, message):
    run_command(["git", "add", *paths])
    status = subprocess.run(["git", "diff", "--cached", "--quiet"], check=False)
    if status.returncode == 0:
        return False
    if status.returncode != 1:
        raise PublishQueueError("Не удалось проверить подготовленные Git-изменения.")
    run_command(["git", "config", "user.name", "github-actions[bot]"])
    run_command(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
    run_command(["git", "commit", "-m", message])
    for attempt in range(1, 6):
        try:
            run_command(["git", "fetch", "origin", BRANCH])
            run_command(["git", "rebase", f"origin/{BRANCH}"])
            run_command(["git", "push", "origin", f"HEAD:{BRANCH}"])
            return True
        except subprocess.CalledProcessError as error:
            detail = error.stderr.strip() or error.stdout.strip()
            subprocess.run(["git", "rebase", "--abort"], check=False, capture_output=True, text=True)
            if attempt == 5:
                raise PublishQueueError(f"Не удалось отправить изменения после пяти попыток: {detail}") from error
            if not sync_repository():
                raise PublishQueueError("Не удалось синхронизировать репозиторий после конфликта.")


def headers(token):
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Cache-Control": "no-cache, no-store, must-revalidate",
        "Pragma": "no-cache",
    }


def notify_site(token, filename, teacher):
    payload = {
        "event_type": EVENT_TYPE,
        "client_payload": {"manifest_file": filename, "teacher": teacher},
    }
    response = requests.post(DISPATCH_URL, json=payload, headers=headers(token), timeout=30)
    if response.status_code != 204:
        raise PublishQueueError(
            f"Сайт не принял событие {EVENT_TYPE}: HTTP {response.status_code}: {response.text[:500]}"
        )
    print(f"[discussions_publish_dispatcher] Сигнал отправлен для {filename}.")


def wait_until_removed(token, filename):
    started = time.monotonic()
    attempt = 0
    while time.monotonic() - started < MAX_OUTPUT_WAIT_SECONDS:
        attempt += 1
        response = requests.get(OUTPUT_URL, headers=headers(token), params={"ref": BRANCH}, timeout=30)
        if response.status_code == 404:
            print(f"[discussions_publish_dispatcher] _output очищен; {filename} обработан.")
            return True
        if response.status_code != 200:
            print(
                f"[discussions_publish_dispatcher] Проверка _output №{attempt}: "
                f"HTTP {response.status_code}; повтор."
            )
        else:
            entries = response.json()
            remaining = [
                item.get("name", "") for item in entries
                if isinstance(item, dict) and item.get("type") == "file"
                and item.get("name", "").endswith(".md")
            ] if isinstance(entries, list) else []
            if filename not in remaining:
                print(f"[discussions_publish_dispatcher] Манифест {filename} удалён из _output.")
                return True
            print(f"[discussions_publish_dispatcher] Ожидание обработки {filename}; проверка №{attempt}.")
        time.sleep(CHECK_INTERVAL_SECONDS)
    print(f"[discussions_publish_dispatcher] Тайм-аут ожидания обработки {filename}.")
    return False


def run_publish_queue():
    token = os.environ.get("MY_FINE_TOKEN", "").strip()
    if not token:
        raise PublishQueueError("MY_FINE_TOKEN не настроен.")
    print("[discussions_publish_dispatcher] Запуск очереди публикации Editor.")

    while True:
        if not sync_repository():
            raise PublishQueueError("Не удалось синхронизировать репозиторий перед циклом.")

        pending_output = output_request_files(token)
        if pending_output is None:
            raise PublishQueueError("Не удалось проверить общий каталог _output.")
        if pending_output:
            pending_manifests = [
                name for name in pending_output if MANIFEST_RE.fullmatch(name)
            ]
            if pending_manifests:
                filename = pending_manifests[0]
                metadata = parse_frontmatter(OUTPUT_DIR / filename)
                teacher = (metadata or {}).get("teacher", "")
                if not teacher or not MANIFEST_RE.fullmatch(filename).group(1) == teacher:
                    raise PublishQueueError(
                        f"Нельзя повторно передать {filename}: teacher не подтверждён."
                    )
                print(
                    f"[discussions_publish_dispatcher] В _output уже находится "
                    f"{filename}; повторно отправляю сигнал для завершения операции."
                )
                notify_site(token, filename, teacher)
                if not wait_until_removed(token, filename):
                    return
            else:
                print(
                    "[discussions_publish_dispatcher] Общий _output занят. "
                    "Ожидаю завершения предыдущей операции."
                )
                if not wait_until_output_empty(token):
                    return
            if not sync_repository():
                raise PublishQueueError("Не удалось синхронизировать репозиторий после очистки _output.")
            continue

        moved = process_prepublication()
        if moved:
            commit_and_push(
                ["_discussions/editor/prepublish", "_input"],
                "Передача подготовленных дискуссий в очередь публикации",
            )
            if not sync_repository():
                raise PublishQueueError("Не удалось синхронизировать репозиторий после передачи манифестов.")

        selected = move_ready_manifest()
        if not selected:
            print("[discussions_publish_dispatcher] Готовых манифестов для публикации нет.")
            return

        commit_and_push(
            ["_input", "_output"],
            f"Передача {selected['name']} в _output",
        )
        if not sync_repository():
            raise PublishQueueError("Не удалось синхронизировать репозиторий после передачи в _output.")

        notify_site(token, selected["name"], selected["teacher"])
        if not wait_until_removed(token, selected["name"]):
            print("[discussions_publish_dispatcher] Очередь остановлена; манифест сохранён в _output.")
            return
        if not sync_repository():
            raise PublishQueueError("Не удалось синхронизировать репозиторий после публикации.")


if __name__ == "__main__":
    try:
        run_publish_queue()
    except (PublishQueueError, DiscussionsProcessorError, DiscussionsAnalyzerError, requests.RequestException) as error:
        print(f"[discussions_publish_dispatcher] Ошибка: {error}", file=sys.stderr)
        raise SystemExit(1)
