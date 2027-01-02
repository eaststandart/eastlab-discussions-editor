#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Перенос готовых к публикации манифестов из prepublish в _input."""

import os
import re
import shutil
from pathlib import Path

PREPUBLISH_DIR = Path("_prepublish")
INPUT_DIR = Path("_input")
MANIFEST_RE = re.compile(r"^discussion-(\d+)-(\d+)-([A-Za-z0-9-]+)\.md$")


class PublicationProcessorError(Exception):
    """Ошибка предварительной обработки подготовленных дискуссий."""


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", text, re.S)
    if not match:
        raise PublicationProcessorError(f"{path}: отсутствует или повреждён frontmatter.")
    values = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise PublicationProcessorError(f"{path}: некорректная строка frontmatter: {line}")
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def process_prepublication():
    """Переносит только published=true; черновики остаются в prepublish."""
    if not PREPUBLISH_DIR.is_dir() or not INPUT_DIR.is_dir():
        raise PublicationProcessorError("Не найдена директория prepublish или _input.")

    moved = []
    for source in sorted(PREPUBLISH_DIR.glob("discussion-*.md")):
        match = MANIFEST_RE.fullmatch(source.name)
        if not match:
            raise PublicationProcessorError(f"Недопустимое имя подготовленного файла: {source.name}")
        discussion_number, comment_id, filename_teacher = match.groups()
        metadata = parse_frontmatter(source)
        published = metadata.get("published", "").lower()
        if published == "false":
            print(f"[publication_processor] Черновик пропущен: {source.name}")
            continue
        if published != "true":
            raise PublicationProcessorError(
                f"{source.name}: published должен быть true или false."
            )
        publish_as_bot = metadata.get("publish_as_bot", "false").lower()
        if publish_as_bot not in ("true", "false"):
            raise PublicationProcessorError(
                f"{source.name}: publish_as_bot должен быть true или false."
            )
        teacher = metadata.get("teacher", "")
        if teacher != filename_teacher:
            raise PublicationProcessorError(
                f"{source.name}: teacher во frontmatter не совпадает с именем файла."
            )
        if str(metadata.get("discussion_number", "")) != discussion_number:
            raise PublicationProcessorError(f"{source.name}: discussion_number не совпадает с именем файла.")
        if str(metadata.get("discussion_comment", "")) != comment_id:
            raise PublicationProcessorError(f"{source.name}: discussion_comment не совпадает с именем файла.")
        timestamp = metadata.get("timestamp", "")
        if not re.fullmatch(r"[1-9]\d*", timestamp):
            raise PublicationProcessorError(f"{source.name}: timestamp должен быть положительным целым числом.")
        date = metadata.get("date", "")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            raise PublicationProcessorError(f"{source.name}: date должен иметь формат YYYY-MM-DD.")

        destination = INPUT_DIR / source.name
        if destination.exists():
            raise PublicationProcessorError(
                f"Нельзя перенести {source.name}: файл уже существует в _input."
            )
        shutil.move(str(source), str(destination))
        moved.append(source.name)
        print(f"[publication_processor] Передан в очередь: {source.name}.")

    print(f"[publication_processor] Комментариев перенесено: {len(moved)}.")
    return moved
