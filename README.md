# Редактор дискуссий

Единый инструмент для работы с GitHub Discussions. Obsidian и веб-интерфейс сайта будут использовать общие режимы, обработчики и рабочие файлы.

## Режимы

- **Main:** `preview`, `replace`.
- **Utility:** `build-map`, `read-comment`.
- **Manager:** `format`, `publish`.

## Модули

- `discussions_editor_main.py` — управление основными режимами.
- `discussions_editor_replacer.py` — логика замены.
- `discussions_editor_manager.py` — управление режимами Manager.
- `discussions_editor_formatter.py` — логика форматирования.
- `build_map.py` и `read_comment.py` — отдельные утилиты.

Структура и реализация будут уточняться поэтапно при переносе существующих обработчиков.
