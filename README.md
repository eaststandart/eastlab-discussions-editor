[![Редактор дискуссий](https://img.shields.io/badge/EastLab-Discussions_Editor-blue.svg?style=flat-square)](https://eaststandart.github.io/discussions-editor/)
[![GitHub Discussions](https://img.shields.io/badge/Дискуссии-GitHub-red.svg?style=flat-square&logo=github)](https://github.com/eaststandart/eaststandart.github.io/discussions/)
[![Журнал изменений](https://img.shields.io/badge/История-Changelog-orange.svg?style=flat-square)](CHANGELOG.md)
[![Планы развития](https://img.shields.io/badge/Планы-Roadmap-yellow.svg?style=flat-square)](ROADMAP.md)
[![Лицензия проекта](https://img.shields.io/github/license/eaststandart/eastlab-discussions-editor?label=Лицензия&style=flat-square&color=teal)](LICENSE)

<h1 align="center">
    Редактор дискуссий
</h1>

<p align="center">
    <i>An integrated tool for managing, editing and publishing GitHub Discussions.</i>
</p>

EastLab Discussions Editor — инструмент для работы с GitHub Discussions сайта [Творческой лаборатории познавательного развития](https://eaststandart.github.io/). Он объединяет веб-интерфейс сайта, отдельный репозиторий рабочих файлов и серверные операции, выполняемые workflow сайта.

### Зачем создан этот репозиторий

1. **Разделение доступа и безопасности:** входящие запросы, подготовленные файлы, настройки преподавателей и отчёты хранятся отдельно от основного репозитория сайта. Операции, требующие прав сайта, выполняются его workflow.
2. **Единая рабочая среда:** веб-интерфейс и файловый процесс Obsidian используют общий репозиторий рабочих файлов и согласованные форматы данных.
3. **Разделение операций:** Replacer и Editor обрабатывают JSON-запросы; Publication работает отдельным потоком через `manifest_file`; Service выполняет предусмотренные файловые действия.

### Как это работает (Краткая логика системы)

Веб-интерфейс использует разные способы выполнения операций:

1. **JSON-запросы:** Replacer и Editor (Format и Read-comment) сохраняют JSON в `_input/` репозитория Editor. Диспетчер переносит один запрос в `_output/` и отправляет сайту событие `repository_dispatch` типа `editor-notify`.
2. **Обработка запроса:** workflow сайта запускает общий диспетчер JSON-запросов, который проверяет данные и вызывает рабочий модуль выбранной операции.
3. **Сохранение результата:** сайт формирует GitHub Actions Artifact. После его успешной загрузки отдельный модуль сохраняет отчёт и подготовленные файлы в репозитории Editor и удаляет обработанный запрос из `_output/`.
4. **Файловые действия:** Service, изменение списка целей, удаление подготовленных файлов и сохранение параметров Publication выполняются непосредственно через GitHub Contents API.
5. **Публикация:** файл с `published: true` передаётся в отдельную очередь Publication. Она проверяет дату и timestamp, отправляет манифест сайту через `manifest_file` и после публикации архивирует файл.

## ЧАСТЬ 1: Серверная автоматизация (`eastlab-discussions-editor`)

В этой части описаны компоненты отдельного репозитория Editor. Они обеспечивают хранение входящих запросов, последовательную обработку очереди, подготовку файлов к публикации, архивирование результатов и передачу сигналов основному сайту.

### 📂 Структура репозитория

<pre>
[eastlab-discussions-editor]
├── 📂 <a href=".github/workflows/">.github/workflows/</a>  # Сценарии обработки запросов и публикации
├── 📂 <a href="_actions/">_actions/</a>           # Диспетчеры очередей и анализаторы файлов
├── 📂 <a href="_data/">_data/</a>              # Настройки преподавателей
├── 📂 _discussions/view/                  # Файлы просмотра, создаваемые после публикации
├── 📂 <a href="_input/">_input/</a>             # Входящие JSON-запросы и файлы публикации
├── 📂 <a href="_output/">_output/</a>            # Очередь активной обработки
├── 📂 <a href="_prepublish/">_prepublish/</a>        # Подготовленные файлы до публикации
├── 📂 <a href="_published/">_published/</a>         # Архив опубликованных файлов
├── 📂 <a href="_report/">_report/</a>             # Отчёты операций Replacer и Editor
├── 📂 <a href="docs/">docs/</a>                # Руководства по работе с Редактором и примеры
├── 📄 CHANGELOG.md          # Журнал изменений проекта
├── 📄 CONTRIBUTING.md       # Правила участия в разработке
├── 📄 LICENSE               # Лицензия проекта
├── 📄 README.md             # Общее описание архитектуры и работы репозитория
├── 📄 ROADMAP.md            # Краткая дорожная карта развития
├── 📄 TRADEMARKS.md         # Правовая информация и условия использования
└── 📄 roadmap.md            # Техническая архитектура и подтверждённые решения
</pre>

#### Назначение директорий

* **`.github/workflows/`** — сценарии GitHub Actions для запуска диспетчера JSON-запросов и отдельного процесса публикации.
* **`_actions/`** — Python-модули диспетчеризации очереди, выбора подготовленных файлов и передачи их в рабочие каталоги.
* **`_data/`** — YAML-настройки преподавателей, используемые при обработке и публикации.
* **`_discussions/view/`** — промежуточные Markdown-представления опубликованных комментариев, которые создаёт модуль Publication в репозитории Editor для просмотра в Obsidian. Это не хранилище Discussions Manager: по согласованной архитектуре Manager будет работать с файлами в `_discussions/` основного репозитория сайта, без вложенной `view/`.
* **`_input/`** — входящие JSON-запросы веб-интерфейса и файлы, передаваемые в очередь публикации.
* **`_output/`** — выходной шлюз, в котором находится один запрос или манифест, переданный сайту для обработки.
* **`_prepublish/`** — подготовленные Markdown-файлы до публикации.
* **`_published/`** — архив Markdown-файлов после публикации.
* **`_report/`** — отчёты направлений и режимов работы Редактора.
* **`docs/`** — пользовательские руководства и примеры работы с Replacer, Editor, Publication и Service.

### Назначение подсистем

* **📂 [Сценарии автоматизации](.github/workflows/README.md)** — `discussions-editor.yml` запускает диспетчер JSON-запросов и отдельную очередь Publication; `discussions-publication.yml` запускает обработку подготовленных файлов.
* **📂 [Управляющие скрипты Python](_actions/README.md)** — `discussions_editor_dispatcher.py` управляет очередью JSON-запросов, `discussions_processor.py` и `discussions_analyzer.py` подготавливают и выбирают манифесты, `discussions_publish_dispatcher.py` управляет очередью Publication.
* **📂 [Конфигурация преподавателей](_data/)** — YAML-файлы с параметрами обработки и публикации для каждого преподавателя.

## ЧАСТЬ 2: Клиентский интерфейс и выполнение операций (`eaststandart.github.io`)

В этой части описаны компоненты Редактора, которые находятся в основном репозитории сайта. Они отвечают за отображение веб-интерфейса, авторизацию пользователя, формирование запросов и выполнение операций с GitHub Discussions. Репозиторий сайта содержит серверные обработчики; отдельный репозиторий Editor остаётся хранилищем запросов, подготовленных файлов, отчётов и настроек.

### Структура папок и компонентов

<pre>
[eaststandart.github.io]
├── 📂 .github/workflows/
│   └── <a href="https://github.com/eaststandart/eaststandart.github.io/blob/main/.github/workflows/discussions-editor.yml">discussions-editor.yml</a>  # Приём запросов и запуск операций
├── 📂 _actions/
│   └── <a href="https://github.com/eaststandart/eaststandart.github.io/tree/main/_actions/discussions_editor">discussions_editor/</a>       # Python-обработчики GitHub Discussions
├── 📂 _includes/
│   └── <a href="https://github.com/eaststandart/eaststandart.github.io/blob/main/_includes/discussions-editor.liquid">discussions-editor.liquid</a> # Шаблон интерфейса
├── 📂 _pages/
│   └── <a href="https://github.com/eaststandart/eaststandart.github.io/blob/main/_pages/discussions-editor.md">discussions-editor.md</a>    # Страница Редактора
└── 📂 assets/
    ├── 📂 css/
    │   └── <a href="https://github.com/eaststandart/eaststandart.github.io/blob/main/assets/css/discussions-editor.css">discussions-editor.css</a> # Стили веб-интерфейса
    └── 📂 js/
        └── <a href="https://github.com/eaststandart/eaststandart.github.io/tree/main/assets/js/discussions-editor">discussions-editor/</a>      # Клиентские JavaScript-модули
</pre>

### Автоматизация и конвейеры (GitHub Actions)

* **`discussions-editor.yml` (Модуль обработки запросов и публикации)**
    * **Когда запускается:** По внешнему сигналу `editor-notify` (событие `repository_dispatch`) из репозитория Editor.
    * **Что делает:** Запускает общий диспетчер обработки JSON-запросов или отдельный поток Publication по `manifest_file`.

### Автономные подсистемы фронтенда и бэкенда

* **[Клиентские JavaScript-модули](https://github.com/eaststandart/eaststandart.github.io/tree/main/assets/js/discussions-editor) (`assets/js/discussions-editor/`)**
    * **Описание:** Изолированная папка со скриптами авторизации, выбора режимов, формирования запросов, загрузки и редактирования Markdown-файлов.
    * *Подробное описание работы каждого JS-файла находится в локальном README внутри этой папки.*

* **[Серверные Python-модули](https://github.com/eaststandart/eaststandart.github.io/tree/main/_actions/discussions_editor) (`_actions/discussions_editor/`)**
    * **Описание:** Подсистема общего диспетчера и специализированных обработчиков Replacer, Editor и Publication для выполнения операций с GitHub Discussions.
    * *Подробное описание логики обработки и работы модулей находится в локальном README внутри этой папки.*

### Системные модули разметки и стилей

* **`discussions-editor.md` (Страница Редактора дискуссий)**
    * **Назначение:** Определяет страницу Редактора в Jekyll, подключает шаблон интерфейса и индивидуальные стили, а также содержит инструкцию для преподавателей по получению доступа.

* **`discussions-editor.liquid` (Модуль шаблона интерфейса Редактора дискуссий)**
    * **Назначение:** Формирует блок авторизации, выбор режима, параметры операции и область редактирования.

* **`discussions-editor.css` (Модуль стилей веб-страницы Редактора)**
    * **Назначение:** Оформляет элементы авторизации, формы, статусы, рабочие блоки и адаптивное отображение страницы.

## ⚖️ Лицензирование и правообладание

Материалы проекта, включая исходный код, техническую документацию и инструкции, распространяются на условиях лицензии [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).

Полные условия лицензирования и правила использования наименования проекта приведены в документах:

- Лицензия проекта [LICENSE](LICENSE).
- Правовая информация и условия использования [TRADEMARKS](TRADEMARKS.md).

## 🤝 Соавторство и вклад в развитие проекта

Мы открыты для сотрудничества и приветствуем участие в развитии Редактора дискуссий. Правила разработки, технические требования и порядок внесения изменений описаны в файле [CONTRIBUTING.md](CONTRIBUTING.md).

