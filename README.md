[![Редактор дискуссий](https://img.shields.io/badge/EastLab-Discussions_Editor-blue.svg?style=flat-square)](https://eaststandart.github.io/discussions-editor/)
[![GitHub Discussions](https://img.shields.io/badge/Дискуссии-GitHub-red.svg?style=flat-square&logo=github)](https://github.com/eaststandart/eaststandart.github.io/discussions/)
[![Журнал изменений](https://img.shields.io/badge/История-Changelog-orange.svg?style=flat-square)](CHANGELOG.md)
[![Планы развития](https://img.shields.io/badge/Планы-Roadmap-yellow.svg?style=flat-square)](ROADMAP.md)
[![Лицензия проекта](https://img.shields.io/github/license/eaststandart/eastlab-discussions-editor?label=Лицензия&style=flat-square&color=teal)](LICENSE)
[![Техническая документация](https://img.shields.io/badge/Документация-README-green.svg?style=flat-square)](https://github.com/eaststandart/eaststandart.github.io/tree/main/_actions/discussions_editor)

<h1 align="center">
    Редактор дискуссий
</h1>

<p align="center">
    <i>An integrated tool for managing, editing and publishing GitHub Discussions.</i>
</p>

EastLab Discussions Editor — инструмент для работы с GitHub Discussions сайта [Творческой лаборатории познавательного развития](https://eaststandart.github.io/). Он объединяет веб-интерфейс сайта, отдельный репозиторий рабочих файлов и серверную автоматизацию выполнения операций.

### Зачем создан этот репозиторий

1. **Разделение доступа и безопасности:** запросы, подготовленные файлы, настройки преподавателей и отчёты хранятся отдельно от основного репозитория сайта. Пользователям не требуется предоставлять прямой доступ на запись к репозиторию сайта.
2. **Единая рабочая среда:** веб-интерфейс и файловый процесс Obsidian используют общие рабочие каталоги и настройки.
3. **Централизованная обработка:** операции с GitHub Discussions выполняются на стороне сайта в workflow с необходимыми правами доступа.

### Как это работает (Краткая логика системы)

Редактор принимает запросы через веб-интерфейс сайта или подготовленные рабочие файлы и передаёт их на выполнение:

1. **Подготовка запроса:** пользователь выбирает направление и режим работы, задаёт параметры либо выбирает подготовленный файл.
2. **Передача запроса:** веб-интерфейс сохраняет JSON в `_input/` репозитория Editor. Диспетчер очереди переносит один запрос в `_output/` и отправляет сайту событие `repository_dispatch` типа `editor-notify`.
3. **Выполнение операции:** workflow сайта запускает общий диспетчер, который вызывает соответствующий обработчик GitHub Discussions.
4. **Получение результата:** отчёт и подготовленные файлы сохраняются в рабочих каталогах репозитория Editor. Для отдельного направления Publication используется самостоятельный поток по `manifest_file`.

## ЧАСТЬ 1: Серверная автоматизация (`eastlab-discussions-editor`)

В этой части описаны компоненты отдельного репозитория Editor. Они обеспечивают хранение входящих запросов, последовательную обработку очереди, подготовку файлов к публикации, архивирование результатов и передачу сигналов основному сайту.

### Структура репозитория

<pre>
[eastlab-discussions-editor]
├── 📂 <a href=".github/workflows/">.github/workflows/</a>  # Сценарии обработки запросов и публикации
├── 📂 <a href="_actions/">_actions/</a>           # Диспетчеры очередей и анализаторы файлов
├── 📂 <a href="_data/">_data/</a>              # Настройки преподавателей
├── 📂 <a href="_input/">_input/</a>             # Входящие JSON-запросы и файлы публикации
├── 📂 <a href="_output/">_output/</a>            # Очередь активной обработки
├── 📂 <a href="_prepublish/">_prepublish/</a>        # Подготовленные файлы до публикации
├── 📂 <a href="_published/">_published/</a>         # Архив опубликованных файлов
├── 📂 <a href="_report/">_report/</a>             # Отчёты выполненных операций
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
* **`_input/`** — входящие JSON-запросы веб-интерфейса и файлы, передаваемые в очередь публикации.
* **`_output/`** — выходной шлюз, в котором находится один запрос или манифест, переданный сайту для обработки.
* **`_prepublish/`** — подготовленные Markdown-файлы до публикации.
* **`_published/`** — архив Markdown-файлов после публикации.
* **`_report/`** — отчёты направлений и режимов работы Редактора.
* **`docs/`** — пользовательские руководства и примеры работы с Replacer, Editor, Publication и Service.

### Назначение подсистем

* **[Диспетчеры и обработка запросов](https://github.com/eaststandart/eastlab-discussions-editor/tree/main/_actions)** — `discussions_editor_dispatcher.py` последовательно выбирает самый ранний JSON-запрос, переносит его в `_output/` и отправляет сигнал сайту. `discussions_processor.py` проверяет подготовленные файлы, а `discussions_analyzer.py` выбирает готовый к публикации файл.
* **[Отдельный диспетчер публикации](https://github.com/eaststandart/eastlab-discussions-editor/blob/main/_actions/discussions_publish_dispatcher.py)** — `discussions_publish_dispatcher.py` управляет очередью подготовленных файлов и передаёт их в отдельный поток Publication.
* **[Настройки преподавателей](https://github.com/eaststandart/eastlab-discussions-editor/tree/main/_data)** — YAML-файлы с параметрами обработки и публикации для каждого преподавателя.

Подробная спецификация серверных модулей сайта приведена в [README подсистемы Discussions Editor](https://github.com/eaststandart/eaststandart.github.io/blob/main/_actions/discussions_editor/README.md).

## ЧАСТЬ 2: Веб-интерфейс и выполнение операций (`eaststandart.github.io`)

В этой части описаны компоненты Редактора, которые находятся в основном репозитории сайта. Они отвечают за отображение веб-интерфейса, авторизацию пользователя, формирование запросов и выполнение операций с GitHub Discussions.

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

### Назначение подсистем

* **[Workflow приёма запросов и публикации](https://github.com/eaststandart/eaststandart.github.io/blob/main/.github/workflows/README.md)** — `discussions-editor.yml` принимает событие `editor-notify`. Для JSON-запросов он запускает общий диспетчер и сохраняет результат как GitHub Actions Artifact; для Publication запускает отдельный модуль публикации по `manifest_file`.
* **[Серверные Python-модули](https://github.com/eaststandart/eaststandart.github.io/tree/main/_actions/discussions_editor)** — общий диспетчер и специализированные обработчики Replacer, Editor и Publication. Подробное описание находится в локальном [README](https://github.com/eaststandart/eaststandart.github.io/blob/main/_actions/discussions_editor/README.md).
* **[Клиентские JavaScript-модули](https://github.com/eaststandart/eaststandart.github.io/tree/main/assets/js/discussions-editor)** — авторизация, выбор режимов, формирование запросов, загрузка и редактирование Markdown-файлов. Подробное описание находится в локальном [README](https://github.com/eaststandart/eaststandart.github.io/blob/main/assets/js/discussions-editor/README.md).
* **`discussions-editor.md` (Страница Редактора)** — подключает шаблон интерфейса и таблицу стилей, а также содержит инструкцию для преподавателей по получению доступа.
* **`discussions-editor.liquid` (Шаблон интерфейса)** — формирует блок авторизации, выбор режима, параметры операции и область редактирования.
* **`discussions-editor.css` (Стили интерфейса)** — оформляет элементы авторизации, формы, статусы, рабочие блоки и адаптивное отображение страницы.

## ⚖️ Лицензирование и правообладание

Материалы проекта, включая исходный код, техническую документацию и инструкции, распространяются на условиях лицензии [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).

Полные условия лицензирования и правила использования наименования проекта приведены в документах:

- Лицензия проекта [LICENSE](LICENSE).
- Правовая информация и условия использования [TRADEMARKS](TRADEMARKS.md).

## 🤝 Соавторство и вклад в развитие проекта

Мы открыты для сотрудничества и приветствуем участие в развитии Редактора дискуссий. Правила разработки, технические требования и порядок внесения изменений описаны в файле [CONTRIBUTING.md](CONTRIBUTING.md).

## Документация и правила работы

Техническая архитектура, структура модулей, параметры режимов, взаимодействие репозиториев, настройки преподавателей и подтверждённые решения проекта описаны в [технической дорожной карте](roadmap.md). Пользовательские инструкции и примеры работы собраны в каталоге [docs/](docs/README.md). Краткие описания отдельных подсистем приведены в локальных README соответствующих каталогов.
