## Управляющие скрипты (Python)

В каталоге `_actions/` находятся четыре скрипта рабочего репозитория Редактора. Два диспетчера управляют очередями, а два вспомогательных модуля проверяют и выбирают подготовленные манифесты.

### Структура папки

~~~text
[eastlab-discussions-editor]
└── _actions/
    ├── discussions_editor_dispatcher.py  # Диспетчер JSON-запросов
    ├── discussions_processor.py          # Передача готовых манифестов в очередь
    ├── discussions_analyzer.py           # Выбор манифеста для публикации
    └── discussions_publish_dispatcher.py # Диспетчер очереди публикации
~~~

### Диспетчер JSON-запросов

* **`discussions_editor_dispatcher.py` (Диспетчер очереди JSON-запросов)**
  * **Назначение:** Последовательно передаёт JSON-запросы из `_input/` в `_output/` и уведомляет репозиторий сайта.
  * **Логика работы:** Синхронизирует `main`, проверяет имена файлов и JSON-поля, выбирает запрос с наименьшим timestamp, переносит один файл в `_output/` и отправляет событие `repository_dispatch` типа `editor-notify`. В `client_payload` передаются имя файла и объект запроса. Диспетчер ждёт удаления файла из `_output/` и только после этого берёт следующий запрос.

### Модули подготовки очереди публикации

* **`discussions_processor.py` (Модуль предварительной обработки манифестов)**
  * **Назначение:** Передаёт подготовленные файлы из `_prepublish/` в очередь `_input/`.
  * **Логика работы:** Проверяет имя файла и Front Matter. Переносит только файлы с `published: true`; черновики с `published: false` остаются в `_prepublish/`. Проверяет совпадение teacher и идентификаторов с именем файла, а также формат date и timestamp.

* **`discussions_analyzer.py` (Модуль выбора готового манифеста)**
  * **Назначение:** Выбирает один манифест из `_input/`, который можно передать на публикацию.
  * **Логика работы:** Сортирует файлы по timestamp, пропускает черновики, будущие даты и файлы с некорректными метаданными. Дата сравнивается с текущей датой по часовому поясу `Asia/Vladivostok`. Выбранный файл перемещается в `_output/`, если выходной шлюз свободен.

* **`discussions_publish_dispatcher.py` (Диспетчер очереди публикации)**
  * **Назначение:** Последовательно передаёт готовые манифесты сайту через общий каталог `_output/`.
  * **Логика работы:** Сначала проверяет, не занят ли `_output/` JSON-запросом или предыдущим манифестом. Затем запускает Processor и Analyzer, передаёт один готовый файл в `_output/`, отправляет событие `editor-notify` с полями `manifest_file` и `teacher` и ждёт удаления манифеста сайтом. После освобождения шлюза переходит к следующему файлу.

### Контур сквозной цепочки модулей

~~~text
[discussions-editor.yml]
        |
        v
[discussions_editor_dispatcher.py]
        |
        v
[_input/request-*.json] -> [_output/request-*.json]
        |
        v
[repository_dispatch: editor-notify]
        |
        v
[Workflow сайта: JSON-операция]
        |
        v
[Удаление обработанного JSON из _output/]
        |
        v
[discussions_publish_dispatcher.py]
        |
        +--> [discussions_processor.py]
        |
        +--> [discussions_analyzer.py]
        |
        v
[_input/discussion-*.md] -> [_output/discussion-*.md]
        |
        v
[repository_dispatch: editor-notify]
        |
        v
[Workflow сайта: публикация]
        |
        v
[Архивирование и удаление манифеста из _output/]
~~~
