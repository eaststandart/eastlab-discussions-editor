#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Выбор одного готового манифеста Editor из очереди _input."""

import re
import shutil
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

INPUT_DIR = Path("_input")
OUTPUT_DIR = Path("_output")
MANIFEST_RE = re.compile(r"^discussion-(\d+)-(\d+)-([A-Za-z0-9-]+)\.md$")


class PublicationAnalyzerError(Exception):
    """Ошибка анализа очереди публикации."""


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", text, re.S)
    if not match:
        return None
    values = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def current_vladivostok_date():
    return datetime.now(ZoneInfo("Asia/Vladivostok")).date()


def select_ready_manifest():
    """Ищет по timestamp по возрастанию, пропуская черновики и будущие даты."""
    if not INPUT_DIR.is_dir() or not OUTPUT_DIR.is_dir():
        raise PublicationAnalyzerError("Не найдена директория _input или _output.")
    output_files = sorted(
        path.name for path in OUTPUT_DIR.iterdir()
        if path.is_file() and path.name != ".gitkeep"
    )
    if output_files:
        print(f"[publication_analyzer] _output занят: {output_files[0]}.")
        return None

    candidates = []
    for path in INPUT_DIR.glob("discussion-*.md"):
        match = MANIFEST_RE.fullmatch(path.name)
        if not match:
            print(f"[publication_analyzer] Недопустимое имя пропущено: {path.name}.")
            continue
        metadata = parse_frontmatter(path)
        if not metadata:
            print(f"[publication_analyzer] Повреждён frontmatter, пропуск: {path.name}.")
            continue
        timestamp = metadata.get("timestamp", "")
        if not re.fullmatch(r"[1-9]\d*", timestamp):
            print(f"[publication_analyzer] Некорректный timestamp, пропуск: {path.name}.")
            continue
        candidates.append((int(timestamp), path.name, path, metadata))

    candidates.sort(key=lambda item: (item[0], item[1]))
    today = current_vladivostok_date()

    for timestamp, name, path, metadata in candidates:
        if metadata.get("published", "").lower() != "true":
            print(f"[publication_analyzer] Пропущен черновик published=false: {name}.")
            continue
        date_text = metadata.get("date", "")
        try:
            publish_date = date.fromisoformat(date_text)
        except ValueError:
            print(f"[publication_analyzer] Некорректная дата, пропуск: {name}.")
            continue
        if publish_date > today:
            print(f"[publication_analyzer] Будущая дата {date_text}, пропуск: {name}.")
            continue
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_text):
            print(f"[publication_analyzer] Дата должна иметь формат YYYY-MM-DD, пропуск: {name}.")
            continue
        discussion_number, comment_id, filename_teacher = MANIFEST_RE.fullmatch(name).groups()
        if metadata.get("discussion_number") != discussion_number:
            print(f"[publication_analyzer] discussion_number не совпадает с именем, пропуск: {name}.")
            continue
        if metadata.get("discussion_comment") != comment_id:
            print(f"[publication_analyzer] discussion_comment не совпадает с именем, пропуск: {name}.")
            continue
        teacher = metadata.get("teacher", "")
        if not teacher or not re.fullmatch(r"[A-Za-z0-9-]+", teacher):
            print(f"[publication_analyzer] Некорректный teacher, пропуск: {name}.")
            continue
        if teacher != filename_teacher:
            print(f"[publication_analyzer] teacher не совпадает с именем, пропуск: {name}.")
            continue
        return {"path": path, "name": name, "timestamp": timestamp, "teacher": teacher}

    print(f"[publication_analyzer] Комментариев готовых: 0.")
    return None


def move_ready_manifest():
    selected = select_ready_manifest()
    if not selected:
        return None
    destination = OUTPUT_DIR / selected["name"]
    if destination.exists():
        raise PublicationAnalyzerError(f"Файл назначения уже существует: {destination}.")
    shutil.move(str(selected["path"]), str(destination))
    print(
        f"[publication_analyzer] В _output передан один манифест: "
        f"{selected['name']} (timestamp={selected['timestamp']})."
    )
    return selected
