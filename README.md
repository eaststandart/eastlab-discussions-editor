# Редактор дискуссий

Единый инструмент для работы с GitHub Discussions. Obsidian и веб-интерфейс сайта будут использовать общие режимы, обработчики и рабочие файлы.

## Режимы

- **Main:** `preview`, `replace`.
- **Utility:** `build-map`, `read-comment`.
- **Manager:** `format`, `publish`.

## Модули

- `discussions_editor_replacer.py` — логика режимов Main: `preview` и `replace`.
- `discussions_editor_formatter.py` — логика режимов Manager: `format` и `publish`.
- `build_map.py` и `read_comment.py` — отдельные утилиты.

Управляющий скрипт выбирает нужный обработчик по типу режима. Структура и реализация будут уточняться поэтапно при переносе существующих обработчиков.
