## Автоматизация и конвейеры (GitHub Actions)

В каталоге `.github/workflows/` находятся два workflow рабочего репозитория Редактора: один обслуживает JSON-очередь и затем запускает очередь публикации, второй запускает очередь публикации при изменении подготовленных файлов или вручную.

### Структура папки

~~~text
[eastlab-discussions-editor]
└── .github/
    └── workflows/
        ├── README.md                     # Описание автоматизации
        ├── discussions-editor.yml        # JSON-очередь и последующий запуск Publication
        └── discussions-publication.yml   # Отдельный запуск очереди публикации
~~~

### discussions-editor.yml

Workflow запускает диспетчер JSON-запросов, а после его завершения — диспетчер очереди публикации.

- **События запуска:** push файлов `_input/request-*.json`, ручной запуск через `workflow_dispatch` и расписание.
- **Расписание:** ежедневно в 01:37 и 10:12 по времени Владивостока (`Asia/Vladivostok`).
- **Среда выполнения:** Ubuntu, Python 3.10; устанавливается библиотека `requests`.
- **Права:** `contents: write`.
- **Секрет:** `MY_FINE_TOKEN` передаётся обоим диспетчерам для синхронизации репозитория и отправки события сайту.
- **Последовательность запусков:** группа `discussions-editor-dispatcher` и `cancel-in-progress: false` не позволяют отменять текущий запуск из-за нового события.

### Последовательность работы

1. Workflow получает репозиторий с полной историей Git и настраивает Python 3.10.
2. Запускает `_actions/discussions_editor_dispatcher.py`.
3. Диспетчер проверяет JSON-файлы в `_input/`, выбирает самый ранний запрос, переносит его в `_output/`, отправляет событие `editor-notify` репозиторию сайта и ожидает удаления файла из `_output/`.
4. После завершения JSON-очереди workflow запускает `_actions/discussions_publish_dispatcher.py`.
5. Диспетчер очереди публикации проверяет подготовленные манифесты и передаёт готовые файлы в отдельный поток публикации.

### discussions-publication.yml

Workflow запускает очередь Publication при изменении подготовленных файлов.

- **События запуска:** push изменений в `_prepublish/**` и ручной запуск через `workflow_dispatch`.
- **Среда выполнения:** Ubuntu, Python 3.10; устанавливается библиотека `requests`.
- **Запускаемый скрипт:** `_actions/discussions_publish_dispatcher.py`.
- **Права:** `contents: write` и `discussions: write`.
- **Секрет:** `MY_FINE_TOKEN` передаётся диспетчеру для синхронизации репозитория и отправки события сайту.
- **Последовательность запусков:** группа `discussions-publication-dispatcher` и `cancel-in-progress: false` не позволяют отменять текущую обработку.
