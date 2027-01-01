## Автоматизация и конвейеры (GitHub Actions)

В каталоге `.github/workflows/` находятся сценарии последовательной обработки JSON-запросов Редактора и отдельного запуска очереди публикации подготовленных комментариев.

### Структура папки

~~~text
[eastlab-discussions-editor]
└── .github/
    └── workflows/
        ├── README.md                     # Описание автоматизации
        ├── discussions-editor.yml        # Запуск диспетчера запросов
        └── discussions-publication.yml   # Запуск очереди Publication
~~~

### discussions-editor.yml

Workflow запускает диспетчер очереди JSON-запросов и затем отдельный диспетчер Publication.

- **События запуска:** добавление или изменение файла `request-*.json` в `_input/` (событие `push`), ручной запуск через `workflow_dispatch`, а также расписание.
- **Расписание:** ежедневно в 01:37 и 10:12 по времени Владивостока (`Asia/Vladivostok`).
- **Среда выполнения:** Ubuntu, Python 3.10, библиотека `requests`.
- **Права:** `contents: write`, необходимые для работы с содержимым репозитория.
- **Секреты:** `MY_FINE_TOKEN` передаётся диспетчерам через переменную окружения.
- **Последовательность запусков:** группа `discussions-editor-dispatcher` и параметр `cancel-in-progress: false` не позволяют отменять уже запущенный процесс из-за нового запуска.

### Последовательность работы

1. GitHub Actions запускает workflow по одному из настроенных событий.
2. Workflow получает репозиторий с полной историей Git и настраивает Python 3.10.
3. Устанавливает библиотеку `requests`.
4. Запускает `_actions/discussions_editor_dispatcher.py`, который последовательно передаёт JSON-запросы основному сайту.
5. После обработки JSON-очереди запускает `_actions/discussions_publish_dispatcher.py` для передачи подготовленных манифестов в отдельный поток Publication.

### discussions-publication.yml

Workflow предназначен для запуска очереди Publication при изменении подготовленных файлов в `_prepublish/` или вручную.

- **События запуска:** изменение файлов в `_prepublish/` (событие `push`) и ручной запуск через `workflow_dispatch`.
- **Среда выполнения:** Ubuntu, Python 3.10, библиотека `requests`.
- **Запускаемый скрипт:** `_actions/discussions_publish_dispatcher.py`.
- **Права:** `contents: write` и `discussions: write`, необходимые для обработки файлов и публикации комментариев.
- **Секреты:** `MY_FINE_TOKEN` передаётся диспетчеру через переменную окружения.
- **Последовательность запусков:** группа `discussions-publication-dispatcher` и параметр `cancel-in-progress: false` не позволяют отменять уже запущенный процесс из-за нового запуска.
