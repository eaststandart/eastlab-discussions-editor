# План переименования Discussions Editor в Comment Editor

## Цель

Последовательно привести названия модулей, каталогов, файлов, репозитория и описаний к назначению проекта: **Comment Editor — Редактор комментариев**.

Работы выполнять небольшими отдельными участками. После каждого участка обновлять этот файл: отмечать выполненное, фиксировать изменённые файлы и commit SHA, указывать следующий шаг.

## Обязательные ограничения

1. Не изменять логику, алгоритмы, условия, последовательность операций и поведение системы.
2. Не переписывать и не форматировать код модулей.
3. Изменять только названия файлов и каталогов, ссылки на эти пути, технические идентификаторы, заголовки и описания.
4. Не менять названия сущностей GitHub Discussions там, где речь действительно идёт о самой платформе GitHub Discussions, её API, обсуждениях, дискуссиях, комментариях и ответах.
5. Не удалять файлы, настройки, данные, историю и существующие рабочие материалы.
6. Не менять репозиторий Конструктора комментариев. Он остаётся только эталоном.
7. Не запускать workflows, публикацию, тесты или сборку без отдельного разрешения.
8. Перед каждым участком показывать конкретный список замен. Выполнять участок только после подтверждения.
9. Если переименование файла потребует изменения Python-import, JavaScript-import или другого исполняемого кода модуля, остановиться и отдельно согласовать минимальную правку. Не менять такие строки самостоятельно.
10. После каждого участка проверять diff и повторно читать изменённые файлы из GitHub. Подтверждать, что изменения ограничены согласованным участком.

## Целевые обозначения

- Название проекта и интерфейса: **Comment Editor / Редактор комментариев**.
- Основной репозиторий после отдельного этапа переименования: `eaststandart/eastlab-comment-editor`.
- Основное семейство имён каталогов и файлов: `comment-editor` для файловых имён и `comment_editor` для Python-каталогов и идентификаторов.
- Старые имена `discussions-editor` и `discussions_editor` сохранять только там, где они обозначают собственно GitHub Discussions, либо до завершения соответствующего этапа миграции.
- Имена режимов и операций (Editor, Replacer, Mapper, Preview, Replace, Format, Read Comment, Publish, Service) не переименовывать без отдельной необходимости.

## Этапы работ

### Этап 1. Полная инвентаризация и таблица соответствий

- [x] Зафиксировать все текущие имена модулей, файлов, каталогов и workflow в репозитории `eastlab-discussions-editor`.
- [x] Зафиксировать все текущие имена модулей, файлов, каталогов и workflow Редактора в репозитории сайта `eaststandart.github.io`.
- [x] Найти все ссылки на эти имена в исходниках, workflow, настройках, документации, README, ссылках сайта и адресах GitHub.
- [x] Составить точную таблицу «текущее имя → новое имя» для каждого объекта.
- [x] Отдельно отметить ссылки и идентификаторы, которые должны остаться прежними, поскольку относятся к GitHub Discussions.
- [x] Выявить зависимости переименования: импорты, пути, workflow triggers, repository_dispatch, Actions secrets/variables, ссылки на artifacts и внешние URL.
- [x] Представить таблицу пользователю и согласовать её до начала переименований.

**Результат этапа:** утверждённая карта замен. Файлы и настройки не изменяются.

### Этап 2. Имена модулей и файлов рабочего репозитория Editor

- [x] Переименовать согласованные Python-модули и служебные файлы в `eastlab-discussions-editor` по утверждённой таблице.
- [x] Переименовать согласованные workflow-файлы.
- [x] Переименовать согласованные YAML-файлы настроек, если их имена относятся к названию системы, а не к GitHub Discussions.
- [x] Обновить только необходимые ссылки на переименованные пути вне кода модулей.
- [x] Проверить, что изменения Python-модулей ограничены согласованными импортами, путями и техническими идентификаторами; логика, алгоритмы, условия и последовательность операций не менялись.
- [x] Если для сохранения работоспособности нужны изменения импортов внутри модулей, остановиться и согласовать их отдельно.

### Этап 3. Имена модулей и каталогов сайта

- [x] Переименовать каталог серверных модулей `_actions/discussions_editor/` в согласованное целевое имя.
- [x] Переименовать согласованные Python-модули внутри каталога по утверждённой таблице.
- [x] Переименовать каталог клиентских модулей `assets/js/discussions-editor/` и относящиеся к нему файлы, если это предусмотрено утверждённой таблицей.
- [x] Переименовать согласованные файлы шаблона, страницы и стилей.
- [x] Переименовать workflow-файлы, относящиеся к Редактору.
- [x] Обновить ссылки на новые пути в шаблонах, страницах и конфигурации сайта.
- [x] Проверить, что изменения JavaScript и Python-модулей ограничены согласованными путями, импортами и техническими идентификаторами; логика и поведение не менялись.

### Этап 4. Технические идентификаторы и настройки интеграции

- [x] Сверить и согласованно переименовать технические идентификаторы, связанные с названием системы: workflow names, concurrency groups, job identifiers, dispatch labels и внутренние имена.
- [x] Проверить согласованность отправителя и получателя событий между двумя репозиториями.
- [x] Проверить ссылки на workflow-файлы, каталоги и файлы запросов в автоматизации.
- [ ] Проверить настройки GitHub Actions, секреты и переменные, не раскрывая и не изменяя значения секретов.
- [x] Не менять формат JSON-запросов, Front Matter, названия полей, структуру очередей и протокол обмена, если отдельное изменение не будет согласовано.

### Этап 5. Описания и документация рабочего репозитория

- [x] Обновить корневой `README.md`: название системы, ссылки, дерево каталогов и названия модулей. Имя репозитория и связанные абсолютные URL останутся до этапа 7.
- [x] Обновить `_actions/README.md` и `.github/workflows/README.md`.
- [x] Проверить и обновить документы в `docs/`.
- [x] Проверить `ROADMAP.md`, `CHANGELOG.md`, `CONTRIBUTING.md` и `TRADEMARKS.md`; устаревшие продуктовые названия исправить, если они обнаружены.
- [x] Обновить только относящиеся к системе названия и пути; технические описания GitHub Discussions оставить точными.
- [x] Сверить стиль и структуру README с Конструктором комментариев, не изменяя репозиторий Конструктора.

### Этап 6. Описания и документация сайта

- [x] Обновить README модулей фронтенда и бэкенда.
- [x] Обновить описания в `_includes/`, `_pages/` и документации сайта.
- [x] Обновить ссылки на страницу Редактора и на файлы/каталоги, если их URL изменились.
- [x] Проверить упоминания старых имён во всех связанных файлах сайта.
- [x] Не менять пользовательские сценарии, разметку и стили, кроме согласованных текстовых названий и ссылок.

### Этап 7. Переименование GitHub-репозитория

- [ ] Перед переименованием проверить завершение предыдущих этапов и отсутствие ссылок на старый адрес.
- [ ] Переименовать репозиторий `eaststandart/eastlab-discussions-editor` в `eaststandart/eastlab-comment-editor`.
- [ ] Проверить новый URL репозитория и доступность файлов.
- [ ] Обновить абсолютные ссылки на репозиторий в описаниях, badge, README и документации.
- [ ] Составить список внешних зависимостей, которые могут использовать старый URL: Obsidian submodule, локальные clone remotes, GitHub Pages, сайт и внешние ссылки.
- [ ] Не менять внешние настройки и локальные копии без отдельного согласования.

### Этап 8. Итоговая проверка

- [ ] Повторно выполнить поиск старых имён во всех двух репозиториях.
- [ ] Разобрать каждое оставшееся совпадение: устаревшее имя системы или корректное упоминание GitHub Discussions.
- [ ] Проверить все переименованные пути и ссылки.
- [ ] Проверить diff каждого этапа и подтвердить отсутствие изменений логики и кода модулей.
- [ ] Сверить согласованность имён workflow и интеграции между репозиториями.
- [ ] Зафиксировать итоговые commit SHA и перечень оставшихся ограничений.
- [ ] Не запускать workflows и не выполнять публикацию без отдельного разрешения.

## Журнал выполнения

### Текущее состояние

- План создан.
- Этап 1: выполнен; инвентаризация и таблица соответствий завершены и согласованы.
- Этап 2: выполнен; файлы, workflow и настройки рабочего репозитория переименованы.
- Этап 3: выполнен; серверные и клиентские модули, каталог, CSS, Liquid, страница и workflow сайта переименованы.
- Этап 4: выполнен по согласованным техническим идентификаторам и интеграции; проверка наличия Actions secrets/variables остаётся отдельным пунктом.
- Этап 5: выполнен; документация и описания проверены, структура корневого README сверена с README Конструктора без изменений эталонного репозитория.
- Этап 6: выполнен; описания, ссылки и пользовательские инструкции сайта проверены и обновлены.
- Этап 7: ожидает отдельного выполнения; имя репозитория пока не менялось.
- Этап 8: ожидает итоговой проверки после этапа 7; workflows, тесты, сборка и публикация без отдельного разрешения не запускались.

### История изменений по плану

| Дата | Этап | Результат | Commit |
|---|---|---|---|
| 2027-01-02 | Подготовка плана | Создан план поэтапного переименования. Другие файлы не изменялись. | Заполняется после сохранения |

## Текущая точка продолжения

Проверка наличия Actions secrets/variables недоступна через используемое GitHub-подключение; значения секретов не запрашивались и не изменялись. Следующий этап — отдельно согласовать переименование репозитория `eaststandart/eastlab-discussions-editor` в `eaststandart/eastlab-comment-editor` (Этап 7), затем выполнить итоговую проверку (Этап 8). Не запускать workflows, тесты, сборку и публикацию без отдельного разрешения.


### Первичная инвентаризация — 2027-01-02

**Проверены деревья `main` двух репозиториев. Изменения исходников и настроек не выполнялись.**

Рабочий репозиторий `eastlab-discussions-editor`:
- Workflow: `.github/workflows/discussions-editor.yml`, `.github/workflows/discussions-publication.yml`.
- Python-модули: `discussions_editor_dispatcher.py`, `discussions_analyzer.py`, `discussions_processor.py`, `discussions_publish_dispatcher.py`.
- Файлы настроек: `_data/discussions-editor-eastemitting.yml`, `_data/discussions-editor-eaststandart.yml`.
- Документация: `README.md`, `_actions/README.md`, `.github/workflows/README.md`, файлы в `docs/`.
- В README уже используются названия «Редактор комментариев» в отдельных местах, но старые технические имена ещё присутствуют.

Репозиторий сайта `eaststandart.github.io`:
- Workflow: `.github/workflows/discussions-editor.yml`.
- Серверный каталог: `_actions/discussions_editor/` с 20 Python-модулями и README.
- Клиентский каталог: `assets/js/discussions-editor/` с 12 JavaScript-модулями и README.
- Шаблон: `_includes/discussions-editor.liquid`.
- Страница: `_pages/discussions-editor.md`.
- Стили: `assets/css/discussions-editor.css`.
- Дополнительные описания и ссылки находятся в корневом README и README каталогов `_actions/`, `assets/js/`, `assets/css/`, `_includes/`, `_pages/`, `.github/workflows/`.

**Обнаруженные зависимости, требующие отдельного решения:**
- `discussions_publish_dispatcher.py` импортирует `discussions_editor_dispatcher.py`, `discussions_analyzer.py` и `discussions_processor.py`. Переименование этих файлов потребует изменения строк импортов.
- Серверный диспетчер сайта импортирует другие Python-модули из `_actions/discussions_editor/`; переименование файлов/каталога потребует обновления импортов и путей.
- Клиентские JavaScript-модули обращаются к репозиторию, YAML-настройкам и файлам по текущим путям. Переименование репозитория, каталога или файлов настроек потребует обновления строк путей в исполняемых модулях.
- Шаблон сайта подключает JavaScript/CSS и страницу; переименование каталогов и файлов потребует обновления ссылок и путей подключения.
- Имена `editor-notify`, названия групп concurrency, workflow names и идентификаторы localStorage рассматриваются отдельно. `editor-notify` сохраняется как протокол обмена; переименование ключей localStorage согласовано и выполнено.
- GitHub code search не вернул результаты для рабочего репозитория Editor; его дерево файлов прочитано полностью. Поэтому проверка текстовых ссылок внутри него ещё требует дополнительного способа поиска.

**Предварительный принцип именования для согласования:**
- `discussions-editor` → `comment-editor` для имён каталогов и файлов интерфейса.
- `discussions_editor` → `comment_editor` для Python-каталогов и идентификаторов.
- Для серверных Python-модулей сайта в уточнённой таблице используется согласованное семейство `ce_` с уточнением операции (`ce_format_`, `ce_replace_`, `ce_publish_`). Для отдельных модулей рабочего репозитория Editor используются смысловые имена `comment_editor_` и `publication_` согласно таблице ниже.
- Названия, относящиеся непосредственно к платформе GitHub Discussions, сохранять.

**Состояние Этапа 1:** первичная инвентаризация выполнена; полная карта замен и проверка всех ссылок ещё не завершены. Переименования не начинались. Следующий шаг — подготовить и согласовать точную таблицу имён, включая решение о допустимых минимальных изменениях импортов и строк путей без изменения логики модулей.


### Согласованная таблица соответствий

Таблица ниже содержит согласованные соответствия исходных и целевых имён. Фактическое выполнение этапов отражено в журнале ниже.

| Объект | Текущее имя | Предлагаемое имя |
|---|---|---|
| Репозиторий Editor | `eastlab-discussions-editor` | `eastlab-comment-editor` |
| Workflow Editor | `.github/workflows/discussions-editor.yml` | `.github/workflows/comment-editor.yml` |
| Workflow публикации | `.github/workflows/discussions-publication.yml` | `.github/workflows/comment-publication.yml` |
| Python-диспетчер запросов | `_actions/discussions_editor_dispatcher.py` | `_actions/comment_editor_dispatcher.py` |
| Python-анализатор публикации | `_actions/discussions_analyzer.py` | `_actions/publication_analyzer.py` |
| Python-обработчик публикации | `_actions/discussions_processor.py` | `_actions/publication_processor.py` |
| Python-диспетчер публикации | `_actions/discussions_publish_dispatcher.py` | `_actions/publication_dispatcher.py` |
| Файлы настроек | `_data/discussions-editor-{teacher}.yml` | `_data/comment-editor-{teacher}.yml` |
| Workflow сайта | `.github/workflows/discussions-editor.yml` | `.github/workflows/comment-editor.yml` |
| Каталог серверных модулей сайта | `_actions/discussions_editor/` | `_actions/comment_editor/` |
| Главный серверный диспетчер | `discussions_editor.py` | `comment_editor_dispatcher.py` |
| Gate closer | `de_gate_closer.py` | `ce_gate_closer.py` |
| GitHub API | `de_github_api.py` | `ce_github_api.py` |
| Request parser | `de_request_parser.py` | `ce_request_parser.py` |
| Result saver | `de_result_saver.py` | `ce_result_saver.py` |
| Format comment | `dee_format_comment.py` | `ce_format_comment.py` |
| Format files | `dee_format_files.py` | `ce_format_files.py` |
| Format getdata | `dee_format_getdata.py` | `ce_format_getdata.py` |
| Format Markdown | `dee_format_markdown.py` | `ce_format_markdown.py` |
| Format report | `dee_format_report.py` | `ce_format_report.py` |
| Format report links | `dee_format_report_links.py` | `ce_format_report_links.py` |
| Read comment | `dee_read_comment.py` | `ce_format_read_comment.py` |
| Publish comment | `dep_publish_comment.py` | `ce_publish_comment.py` |
| Mapper | `der_mapper.py` | `ce_replace_mapper.py` |
| Mapper data | `der_mapper_data.py` | `ce_replace_mapper_data.py` |
| Mapper report | `der_mapper_report.py` | `ce_replace_mapper_report.py` |
| Preview | `der_preview.py` | `ce_replace_preview.py` |
| Preview report | `der_preview_report.py` | `ce_replace_preview_report.py` |
| Replace | `der_replace.py` | `ce_replace.py` |
| Replace report | `der_replace_report.py` | `ce_replace_report.py` |
| Каталог клиентских модулей сайта | `assets/js/discussions-editor/` | `assets/js/comment-editor/` |
| CSS-файл сайта | `assets/css/discussions-editor.css` | `assets/css/comment-editor.css` |
| CSS-класс интерфейса | `.discussions-editor` | `.comment-editor` |
| Ключи localStorage | `github_discussions_editor_token`, `github_discussions_editor_logged_user` | `github_comment_editor_token`, `github_comment_editor_logged_user` |
| Liquid-шаблон сайта | `_includes/discussions-editor.liquid` | `_includes/comment-editor.liquid` |
| Страница сайта | `_pages/discussions-editor.md` | `_pages/comment-editor.md` |
| URL страницы | `/discussions-editor/` | `/comment-editor/` |

**Клиентские файлы** `01-editor-notify.js` – `12-editor-markdown.js` предлагается пока оставить без переименования: их имена уже описывают назначение модулей и не содержат старого имени системы. Меняется только каталог, в котором они находятся.

**Идентификаторы, которые предлагается сохранить:**
- Событие `editor-notify`: это часть действующего протокола `repository_dispatch`, а не старое имя системы.
- Ключи localStorage переименованы: `github_discussions_editor_token` → `github_comment_editor_token`, `github_discussions_editor_logged_user` → `github_comment_editor_logged_user`. Механизм переноса старых значений не добавлялся; после обновления потребуется повторная авторизация.
- Названия сущностей и API GitHub Discussions, а также поля и форматы JSON/Front Matter.

**Согласованные решения и выполненные изменения:**
1. Названия workflow приведены к `EastLab Comment Editor`, `EastLab Comment Publication` и `EastLab Comment Editor Receiver`. Для двух workflow очереди публикации используется общая concurrency group `comment-editor-dispatcher`; для приёмника сайта — `comment-editor-receiver`. Событие `editor-notify` сохранено.
2. Разрешены только минимальные изменения импортов, путей и внутренних технических идентификаторов, необходимые для переименования. Логика, алгоритмы, условия, функции и порядок операций не меняются.
3. Страница сайта использует URL `/comment-editor/`; ссылки на старую страницу проверены и обновлены. Старое имя репозитория и абсолютные ссылки на него сохраняются до этапа 7.
4. Текстовые ссылки рабочего репозитория и сайта проверены чтением актуальных файлов `main` и поиском совпадений. Найденные устаревшие пути и описания исправлены.

**Проверка уточнённой таблицы — 2027-01-02:** все 20 текущих Python-модулей сайта сопоставлены с отдельными строками таблицы. Целевое имя `ce_format_read_comment.py` согласовано. На момент этой записи Этап 1 оставался незавершённым; он завершён после дополнительной проверки текстовых ссылок в обоих репозиториях.


### Проверка уточнённой таблицы — 2027-01-02

- Сопоставлены все 20 Python-файлов каталога `_actions/discussions_editor/` с таблицей: пропусков текущих модулей нет.
- Подтверждена схема короткого префикса `ce_` для серверных модулей сайта; прежнее предложение использовать для них `comment_editor_` считать отменённым.
- Имена `der_mapper.py`, `der_preview.py`, `der_replace.py`, `dee_read_comment.py`, `dee_format_comment.py`, `dee_format_markdown.py`, `dep_publish_comment.py` сохранены как текущие исходные имена, от которых строится таблица замен.
- Неоднозначность строки `dee_read_comment.py` → `ce_format_read_comment.py` впоследствии разрешена: целевое имя подтверждено пользователем.
- Исходники, настройки, workflow и описания не изменялись в ходе проверки.


### Текстовая проверка рабочего репозитория Editor — 2027-01-02

Проверены все текстовые файлы рабочего репозитория, перечисленные в полном дереве main: README, CHANGELOG, ROADMAP, CONTRIBUTING, TRADEMARKS, оба workflow, README каталога _actions/, четыре Python-скрипта, два YAML-файла настроек и все пять документов docs/. Файлы .gitkeep и LICENSE не содержат путей или ссылок на модули системы и не относятся к карте переименования.

Найдены и учтены ссылки на старые имена репозитория, workflow, Python-файлов, YAML-настроек, URL страницы сайта, каталогов сайта и на событие editor-notify. Последнее сохраняется как часть действующего протокола repository_dispatch. GitHub code search для рабочего репозитория не вернул результатов, поэтому проверка выполнена чтением файлов из main и поиском совпадений по содержимому.

Выявленные зависимости подтверждают, что переименование Python-файлов потребует точечного изменения импортов; переименование workflow и файлов настроек потребует обновления ссылок в документации и/или клиентском коде сайта. Эти изменения будут включаться в отдельные небольшие партии. Код модулей, логика, алгоритмы и порядок операций не изменялись.

**Результат:** текстовая инвентаризация рабочего репозитория завершена. Таблица соответствий содержит все обнаруженные объекты и ранее согласованное имя `dee_read_comment.py` → `ce_format_read_comment.py`. Переименования не выполнялись.


### Этап 2 — партия 1: workflow JSON-очереди — 2027-01-02

**Выполнено в одном коммите:**

- `.github/workflows/discussions-editor.yml` переименован в `.github/workflows/comment-editor.yml`.
- В заголовке `@module` изменено только имя файла.
- В `.github/workflows/README.md` обновлены дерево и заголовок workflow.
- В корневом `README.md` обновлено упоминание workflow рабочего репозитория в разделе сценариев автоматизации.
- В `_actions/README.md` обновлено имя workflow в схеме сквозной цепочки.

**Не изменялись:** `name: EastLab Discussions Editor`, расписание, события запуска, permissions, concurrency, jobs, шаги, команды запуска, имена Python-модулей и их содержимое. Ссылки в корневом README на workflow сайта `eaststandart.github.io` оставлены без изменений: это другой файл с таким же текущим именем.

**Проверка:** GitHub подтвердил статус `renamed` для workflow и ровно три изменённых документа. Новый workflow и все три документа повторно прочитаны из `main`; старый путь workflow больше не существует. Workflow не запускался.

Commit: `fb7148175f1ec527e97d02bea2168be2f9221b13`.


### Этап 2 — партия 2: workflow публикации — 2027-01-02

**Выполнено в одном коммите:**

- `.github/workflows/discussions-publication.yml` переименован в `.github/workflows/comment-publication.yml`.
- В заголовке `@module` изменено только имя файла.
- В `.github/workflows/README.md` обновлены имя файла в дереве и заголовок соответствующего раздела.
- В корневом `README.md` обновлено упоминание workflow рабочего репозитория в разделе сценариев автоматизации.

**Не изменялись:** `name: EastLab Discussions Publication`, события запуска, permissions, concurrency и группа `discussions-publication-dispatcher`, jobs, шаги, команды запуска и Python-модули. Содержимое исполняемых скриптов не изменялось. В `_actions/README.md` ссылок на переименовываемый workflow не обнаружено, поэтому файл не менялся. Упоминания workflow сайта с тем же текущим именем не затрагивались.

**Проверка:** изменения ограничены новым путём workflow и двумя документами. Workflow не запускался.


### Этап 2 — партия 3: Python-диспетчер JSON-очереди — 2027-01-02

**Выполнено в одном коммите:**

- `_actions/discussions_editor_dispatcher.py` переименован в `_actions/comment_editor_dispatcher.py`.
- В новом файле изменена только строка `@module`; остальное содержимое Python-модуля сохранено.
- В `_actions/discussions_publish_dispatcher.py` обновлена только строка импорта функций из переименованного модуля.
- В `.github/workflows/comment-editor.yml` обновлён только путь запуска Python-диспетчера.
- В `.github/workflows/README.md`, `README.md` и `_actions/README.md` обновлены ссылки и упоминания имени файла.

**Не изменялись:** логика, функции, алгоритмы, условия и порядок операций Python-модулей; название workflow, группа concurrency, событие `editor-notify`, параметры и шаги workflow. Другие файлы не затрагивались.

**Проверка:** новый Python-файл, строка импорта, workflow и три документа повторно прочитаны из `main`. Старый путь возвращает HTTP 404. GitHub подтвердил переименование файла и точечные изменения ссылок. Для commit `f56d33c2dbbf303a8fcc7e59a723ebb5e58136cd` workflow runs отсутствуют; workflow не запускался.

Commit: `f56d33c2dbbf303a8fcc7e59a723ebb5e58136cd`.


### Этап 2 — партия 4: Python-анализатор публикации — 2027-01-02

**Выполнено в одном коммите:**

- `_actions/discussions_analyzer.py` переименован в `_actions/publication_analyzer.py`; содержимое файла не изменялось, сохранён исходный blob.
- В `_actions/discussions_publish_dispatcher.py` обновлена только строка импорта: `discussions_analyzer` → `publication_analyzer`.
- В `_actions/README.md` обновлены три упоминания имени файла.
- В корневом `README.md` и `docs/PUBLICATION.md` обновлено по одному упоминанию.

**Не изменялись:** класс `DiscussionsAnalyzerError`, функции, сообщения, алгоритмы, условия и порядок операций анализатора и диспетчера. Workflow и остальные файлы не затрагивались.

**Проверка:** новый файл повторно прочитан; его blob SHA совпадает с исходным файлом, поэтому содержимое сохранено без изменений. Старый путь возвращает HTTP 404. Импорт и все три документа повторно прочитаны из `main`; GitHub подтвердил переименование и точечные изменения ссылок. Для commit `75cff66a8a4f6a3e5b8215571dd21ee02bbfd61e` workflow runs отсутствуют; workflow не запускался.


### Этап 2 — партия 5: модули очереди публикации — 2027-01-02

**Выполнено в одном коммите:**

- `_actions/discussions_processor.py` переименован в `_actions/publication_processor.py`; содержимое файла сохранено без изменений, используется исходный blob.
- `_actions/discussions_publish_dispatcher.py` переименован в `_actions/publication_dispatcher.py`.
- В `publication_dispatcher.py` обновлён только импорт: `discussions_processor` → `publication_processor`.
- В `.github/workflows/comment-publication.yml` обновлён только путь запуска диспетчера: `_actions/publication_dispatcher.py`.
- Обновлены упоминания новых имён в `_actions/README.md`, `README.md`, `.github/workflows/README.md` и `docs/PUBLICATION.md`.

**Не изменялись:** функции, классы, алгоритмы, условия, сообщения, порядок операций и остальное содержимое Python-модулей. Название workflow, concurrency group, событие `editor-notify`, параметры и шаги workflow сохранены.

**Проверка:** GitHub подтвердил оба переименования; blob SHA `publication_processor.py` совпадает с исходным. Старые пути возвращают HTTP 404. Все новые файлы и изменённые документы повторно прочитаны из `main`. Сравнение с предыдущим commit подтвердило изменения только в двух переименованиях, workflow и четырёх документах. Для commit `2e7dae8ccdd340e3041f9fd674f5a7ac8e8090c8` workflow runs отсутствуют; workflow не запускался.

Commit: `2e7dae8ccdd340e3041f9fd674f5a7ac8e8090c8`.


### Этап 2 — партия 6: файлы настроек преподавателей — 2027-01-02

**Выполнено:**

- `_data/discussions-editor-eastemitting.yml` переименован в `_data/comment-editor-eastemitting.yml`.
- `_data/discussions-editor-eaststandart.yml` переименован в `_data/comment-editor-eaststandart.yml`.
- В каждом YAML-файле изменена только строка `@module`, чтобы она соответствовала новому имени файла; настройки и данные сохранены.
- В репозитории сайта `eaststandart/eaststandart.github.io` в `assets/js/discussions-editor/05-editor-format-form.js` (два места) и `assets/js/discussions-editor/07-editor-submit.js` (одно место) обновлён путь `_data/discussions-editor-` → `_data/comment-editor-`.

**Не изменялись:** содержимое настроек преподавателей, структура YAML, логика и поведение JavaScript-модулей. В остальных клиентских JS-файлах каталога `assets/js/discussions-editor/` совпадений со старым префиксом не обнаружено. Модуль `08-editor-format-actions.js` использует `configPath`, сформированный модулем формы, поэтому отдельная правка ему не требуется.

**Проверка:** GitHub подтвердил переименование обоих YAML-файлов; старые пути возвращают HTTP 404. Новые YAML-файлы, два изменённых JS-файла и запись в `replace.md` повторно прочитаны из `main`. Сравнение коммитов подтвердило изменения только в двух переименованиях и двух JS-файлах. Отдельно workflow, тесты и публикация вручную не запускались. После push в репозитории сайта автоматически стартовал workflow `Deploy Jekyll site with Preprocessing` (run #3670); на момент проверки он выполнялся.


### Этап 3 — партия 1: главный серверный диспетчер сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `_actions/discussions_editor/discussions_editor.py` переименован в `_actions/discussions_editor/comment_editor_dispatcher.py`.
- В заголовке `@module` обновлено имя файла.
- В `.github/workflows/discussions-editor.yml` обновлён путь запуска диспетчера.
- В `_actions/discussions_editor/README.md` обновлены дерево файлов, схема вызовов и описание диспетчера.
- В `.github/workflows/README.md` обновлена ссылка на диспетчер.

**Проверка:** GitHub подтвердил статус `renamed` для Python-файла. Сравнение коммитов показало изменения только в переименовании, заголовке `@module`, пути запуска и двух документах. Новый файл и изменённые документы повторно прочитаны из `main`; старый путь возвращает HTTP 404. Импорты, функции, классы, алгоритмы, условия и порядок операций не изменялись. Workflow вручную не запускался.

**Коммит сайта:** `9bc7e3081a371900865c7499172aa19901069e0b`.

### Этап 3 — партия 2: вспомогательные серверные модули сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `_actions/discussions_editor/de_gate_closer.py` переименован в `_actions/discussions_editor/ce_gate_closer.py`; в заголовке `@module` изменено только имя файла.
- `_actions/discussions_editor/de_request_parser.py` переименован в `_actions/discussions_editor/ce_request_parser.py`; в заголовке `@module` изменено только имя файла.
- `_actions/discussions_editor/de_result_saver.py` переименован в `_actions/discussions_editor/ce_result_saver.py`; в заголовке `@module` изменено только имя файла.
- В `comment_editor_dispatcher.py` обновлены два импорта и соответствующие два обращения к модулям: `de_request_parser` → `ce_request_parser`, `de_result_saver` → `ce_result_saver`.
- В `.github/workflows/discussions-editor.yml` обновлён путь запуска `de_gate_closer.py`.
- В `_actions/discussions_editor/README.md` обновлены дерево файлов, схема вызовов и описания трёх модулей; в `.github/workflows/README.md` обновлено упоминание gate closer.

**Не изменялись:** функции, классы, алгоритмы, условия, сообщения и порядок операций модулей. Другие файлы, workflow-настройки и технические идентификаторы не затрагивались.

**Проверка:** GitHub подтвердил статус `renamed` для всех трёх Python-файлов; изменения в каждом ограничены строкой `@module`. Dispatcher, workflow и документы повторно прочитаны из `main`. Старые пути возвращают HTTP 404. Сравнение коммитов подтвердило изменения только в трёх переименованиях, точечных ссылках dispatcher/workflow и двух документах. Для commit сайта workflow runs отсутствуют; workflow не запускался.

**Коммит сайта:** `511e01d071f57faf792d7d34222efb9c9254cd6a`.

### Этап 3 — партия 3: модуль доступа к GitHub API — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `_actions/discussions_editor/de_github_api.py` переименован в `_actions/discussions_editor/ce_github_api.py`; в заголовке `@module` изменено только имя файла.
- В семи зависимых модулях обновлены импорт и обращения к модулю: `dee_format_comment.py`, `dee_format_getdata.py`, `dee_read_comment.py`, `dep_publish_comment.py`, `der_mapper_data.py`, `der_preview.py`, `der_replace.py`.
- В `_actions/discussions_editor/README.md` обновлены дерево файлов и описание модуля.

**Не изменялись:** функции, классы, алгоритмы, условия, сообщения, заголовки запросов и порядок операций. Строки логирования `[de_github_api]` оставлены без изменений. Другие файлы и workflow не затрагивались.

**Проверка:** GitHub подтвердил переименование файла; новый модуль, семь зависимых модулей и README повторно прочитаны из `main`. Старый путь больше не существует. Сравнение коммитов подтвердило изменения только в переименовании, семи зависимостях и README. Workflow не запускался.

**Коммит сайта:** `0045b345e120f1a3a70f0929a141a776064c99ff`.

### Этап 3 — партия 4: модули режима «Обработка» — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `dee_format_comment.py` → `ce_format_comment.py`.
- `dee_format_files.py` → `ce_format_files.py`.
- `dee_format_getdata.py` → `ce_format_getdata.py`.
- `dee_format_markdown.py` → `ce_format_markdown.py`.
- `dee_format_report.py` → `ce_format_report.py`.
- `dee_format_report_links.py` → `ce_format_report_links.py`.
- Обновлены импорты и обращения к этим модулям в шести модулях группы и в `comment_editor_dispatcher.py`.
- В README серверных модулей обновлены дерево файлов и описания.

**Не изменялись:** логика, функции, классы, алгоритмы, условия и порядок операций. Строки логирования с префиксом `[dee_format_comment]` сохранены. Другие модули, каталоги и workflow не затрагивались.

**Проверка:** GitHub подтвердил все шесть переименований. Новые файлы, диспетчер и README повторно прочитаны из `main`; старые пути больше не существуют. Compare подтвердил изменения только в шести переименованиях, диспетчере и README. Workflow не запускался.

**Коммит сайта:** `7317e620e525cb00dc81408aa74cf1f43f0d7576`.

### Этап 3 — партия 5: модули Replacer — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `der_mapper.py` → `ce_replace_mapper.py`.
- `der_mapper_data.py` → `ce_replace_mapper_data.py`.
- `der_mapper_report.py` → `ce_replace_mapper_report.py`.
- `der_preview.py` → `ce_replace_preview.py`.
- `der_preview_report.py` → `ce_replace_preview_report.py`.
- `der_replace.py` → `ce_replace.py`.
- `der_replace_report.py` → `ce_replace_report.py`.
- Обновлены импорты и обращения между модулями, включая главный диспетчер.
- В README серверных модулей обновлены дерево файлов и описания.

**Не изменялись:** логика, функции, классы, алгоритмы, условия и порядок операций.

**Проверка:** GitHub подтвердил все семь переименований. Новые файлы, главный диспетчер и README повторно прочитаны из `main`; старые пути больше не существуют. Compare подтвердил изменения только в семи переименованиях, диспетчере и README. Workflow не запускался.

**Коммит сайта:** `d5e34b3eec685159978545065502acd1c88097a7`.

### Этап 3 — партия 6: модуль чтения комментария — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `_actions/discussions_editor/dee_read_comment.py` переименован в `_actions/discussions_editor/ce_format_read_comment.py`.
- В заголовке `@module` изменено только имя файла.
- В `comment_editor_dispatcher.py` обновлены импорт, вызов `run_read_comment` и обращение к `EditorError`.
- В README серверных модулей обновлены дерево файлов и название модуля.

**Не изменялись:** функции, классы, алгоритмы, условия и порядок операций.

**Проверка:** GitHub подтвердил переименование. Новый модуль, диспетчер и README повторно прочитаны из `main`; старый путь больше не существует. Compare подтвердил изменения только в переименовании, диспетчере и README. Workflow не запускался.

**Коммит сайта:** `4eb0bdbd4eb67e2e70ba619e82f15c32bca553b9`.

### Этап 3 — партия 7: модуль публикации комментария — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `_actions/discussions_editor/dep_publish_comment.py` переименован в `_actions/discussions_editor/ce_publish_comment.py`.
- В заголовке `@module` изменено только имя файла.
- В `.github/workflows/discussions-editor.yml` обновлён путь запуска модуля.
- В README серверных модулей обновлены дерево файлов, схема вызовов и описание.
- В `.github/workflows/README.md` обновлён путь к модулю публикации.

**Не изменялись:** логика, функции, классы, алгоритмы, условия и порядок операций. Строки логирования с префиксом `[dep_publish_comment]` сохранены.

**Проверка:** GitHub подтвердил переименование. Новый модуль, workflow и оба README повторно прочитаны из `main`; старый путь больше не существует. Compare подтвердил изменения только в переименовании и трёх согласованных файлах. Workflow не запускался.

**Коммит сайта:** `d7011a96196fb9b436b77651a81d4a19d3f3eb44`.

### Этап 3 — партия 8: каталог клиентских JavaScript-модулей сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- Каталог `assets/js/discussions-editor/` переименован в `assets/js/comment-editor/`.
- Все 12 JavaScript-файлов перенесены без изменения содержимого и без переименования самих файлов.
- README клиентских модулей перенесён в новый каталог; обновлены его заголовок, описание и пути.
- В `_includes/discussions-editor.liquid` обновлены 12 путей подключения JavaScript.
- В `assets/js/README.md` обновлены дерево каталогов, описание и ссылка на README.
- В корневом `README.md` обновлена ссылка на README клиентских модулей.

**Не изменялись:** содержимое 12 JavaScript-файлов, логика, функции, алгоритмы, условия и порядок операций. CSS, Liquid-шаблон как файл, страница и workflow не переименовывались.

**Проверка:** GitHub Compare подтвердил 12 переименований JavaScript-файлов со статусом `renamed` и нулевыми additions/deletions; SHA всех 12 файлов сохранены. Старый каталог возвращает HTTP 404. Новый каталог, Liquid-подключения и README повторно прочитаны из `main`. Ручной запуск workflow не выполнялся. После push автоматически стартовал workflow `Deploy Jekyll site with Preprocessing`, run #3671; на момент проверки он выполнялся.

**Коммит сайта:** `2d95c14b982cb815b01b088287ca686d9326db63`.


### Этап 3 — партия 9: CSS, Liquid-шаблон, страница и workflow сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- `assets/css/discussions-editor.css` → `assets/css/comment-editor.css`.
- `_includes/discussions-editor.liquid` → `_includes/comment-editor.liquid`.
- `_pages/discussions-editor.md` → `_pages/comment-editor.md`.
- `.github/workflows/discussions-editor.yml` → `.github/workflows/comment-editor.yml`.
- В CSS и Liquid-файле изменены только значения `@module`.
- На странице обновлены permalink на `/comment-editor/`, путь к CSS и подключение Liquid-шаблона.
- В `assets/css/README.md`, `_includes/README.md`, `_pages/README.md` и `.github/workflows/README.md` обновлены имена файлов, пути и соответствующие описания.
- В корневом `README.md` обновлена ссылка на страницу редактора.

**Не изменялись в этой партии:** логика и структура стилей, настройки workflow и протокол события `editor-notify`. CSS-класс `.discussions-editor` переименован в `.comment-editor` в CSS, Liquid и разметке страницы.

**Проверка:** GitHub Compare подтвердил четыре переименования файлов со статусом `renamed`. В CSS и Liquid-файле изменены только строки `@module`; изменения страницы ограничены тремя указанными строками. Все четыре старых пути возвращают HTTP 404. Новые файлы и README повторно прочитаны из `main`. Для commit `3d1f4b313dab77739dc6235a04323cb2c6ea6ddd` push workflow runs не обнаружены. Workflow вручную не запускался.

**Коммиты сайта:** от `2d95c14b982cb815b01b088287ca686d9326db63` до `3d1f4b313dab77739dc6235a04323cb2c6ea6ddd` (13 последовательных коммитов).


### Этап 4 — партия 1: технические идентификаторы workflow — 2027-01-02

**Выполнено:**

В репозитории `eaststandart/eastlab-discussions-editor`:
- В `.github/workflows/comment-editor.yml` имя workflow изменено с `EastLab Discussions Editor` на `EastLab Comment Editor`.
- В этом же файле группа concurrency изменена с `discussions-editor-dispatcher` на `comment-editor-dispatcher`.
- В `.github/workflows/comment-publication.yml` группа concurrency изменена с `discussions-publication-dispatcher` на `comment-publication-dispatcher`.

В репозитории `eaststandart/eaststandart.github.io`:
- В `.github/workflows/comment-editor.yml` имя workflow изменено с `EastLab Discussions Editor Receiver` на `EastLab Comment Editor Receiver`.
- В этом же файле группа concurrency изменена с `discussions-editor-receiver` на `comment-editor-receiver`.

**Не изменялись:** событие `editor-notify`, условия запуска, команды, шаги, последовательность операций и `cancel-in-progress: false`.

**Проверка:** GitHub Compare подтвердил изменения только в трёх согласованных workflow-файлах: два точечных изменения в каждом из двух файлов Editor repo и два в workflow сайта; в workflow публикации изменена только группа concurrency. Все три файла повторно прочитаны из `main`. Для соответствующих commits push workflow runs не обнаружены. Workflow вручную не запускались.

**Коммиты Editor repo:** `2b0cc4b556b744837023d9c200a10775d373181d`, `1bda2d754223de45fa8e5619dc17fee190a1493a`.

**Коммит сайта:** `e75623e8d753b48f2b4dc31ec1ed450402fab4c2`.


### Этап 4 — партия 2: User-Agent модулей сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

В пяти Python-модулях заменено только строковое значение `EastLab-Discussions-Editor` на `EastLab-Comment-Editor`:
- `_actions/discussions_editor/ce_github_api.py` — 1 вхождение.
- `_actions/discussions_editor/ce_request_parser.py` — 1 вхождение.
- `_actions/discussions_editor/ce_gate_closer.py` — 1 вхождение.
- `_actions/discussions_editor/ce_format_comment.py` — 1 вхождение.
- `_actions/discussions_editor/ce_publish_comment.py` — 4 вхождения.

Всего заменено 8 вхождений. Функции, логика, импорты, алгоритмы и остальные строки модулей не изменялись.

**Проверка:** GitHub Compare подтвердил изменения только в пяти согласованных файлах: четыре файла по одной замене и один файл по четырём заменам. Все пять файлов повторно прочитаны из `main`; все восемь значений имеют новое написание. Workflow не запускались.

**Коммиты сайта:** `1088e3e5fb560b13ca1c2fe9c8240c631d9fd42e`, `d4697da87bf7c2c2ae1928b07c4810e37dc1a99d`, `b60250b7198a9c63c428c138a4d6960fdc961dd3`, `abc60c1de90de001a806ee625d5ad7f0395b39bc`, `42cc0e1a41d3020e8bd3b9854c2b37d7733eef0d`.


### Этап 4 — партия 3: идентификаторы workflow и документация — 2027-01-02

**Выполнено в двух репозиториях.**

В `eaststandart/eaststandart.github.io`:
- В `.github/workflows/comment-editor.yml` идентификатор шага `editor-dispatcher` переименован в `comment-editor-dispatcher`; обновлены все пять ссылок на outputs этого шага. Всего 6 замен.
- В `.github/workflows/README.md` concurrency group `discussions-editor-receiver` заменена на `comment-editor-receiver`. 1 замена.

В `eaststandart/eastlab-discussions-editor`:
- В `.github/workflows/comment-publication.yml` отображаемое имя `EastLab Discussions Publication` заменено на `EastLab Comment Publication`. 1 замена.
- В `.github/workflows/README.md` названия concurrency groups `discussions-editor-dispatcher` и `discussions-publication-dispatcher` заменены на `comment-editor-dispatcher` и `comment-publication-dispatcher`. 2 замены.

Всего выполнено 10 точечных замен в четырёх файлах. Логика, команды, outputs, условия, последовательность выполнения и настройки workflow не менялись. Событие `editor-notify` сохранено.

**Проверка:** все четыре файла повторно прочитаны из `main`. GitHub Compare подтвердил изменения только в двух согласованных файлах сайта и двух файлах Editor repo. В workflow сайта проверены все шесть строк шага и outputs. Workflow вручную не запускались.

**Коммиты сайта:** `ea4437338a268c708966c98682a93d8703c690d6`, `bb6b4b49a0520331e9757e6c50c4f0957e1c8081`.
**Коммиты Editor repo:** `ecab808b5fa784784520c1cfbe19ad42c549f0ea`, `8d7879668000d7fd7f7414e4a296e29542b1a37d`.


### Этап 4 — партия 4: названия интерфейса, CSS-класс и ключи localStorage — 2027-01-02

В репозитории `eaststandart/eaststandart.github.io`:
- В `README.md` обновлены название редактора и badge.
- В `_actions/discussions_editor/README.md` и `assets/js/comment-editor/README.md` обновлены ссылки на workflow и Liquid-шаблон, а также описания редактора.
- В `_pages/comment-editor.md` заголовок страницы изменён на «Редактор комментариев».
- CSS-класс `.discussions-editor` переименован в `.comment-editor` в CSS, Liquid и разметке страницы. Сами стили не менялись.
- Ключи localStorage переименованы во всех использующих их JS-модулях: `github_discussions_editor_token` → `github_comment_editor_token`, `github_discussions_editor_logged_user` → `github_comment_editor_logged_user`. Перенос старых значений не реализован; потребуется повторная авторизация.
- В workflow отображаемое имя шага изменено с `Run Discussions Editor Dispatcher` на `Run Comment Editor Dispatcher`.
- В `07-editor-submit.js` обновлены текст commit message и метка console error на `Comment Editor`.
- В README рабочего репозитория обновлены ссылки на страницу, workflow, шаблон, CSS и клиентские модули. Ссылку на серверный каталог оставили до его отдельного переименования.

Имена 12 JavaScript-файлов не менялись. Функции, алгоритмы, условия, порядок операций и схема GitHub API не изменялись.


### Этап 3 — партия 10: каталог серверных модулей сайта — 2027-01-02

**Выполнено в репозитории `eaststandart/eaststandart.github.io`:**

- Каталог `_actions/discussions_editor/` переименован в `_actions/comment_editor/`.
- Все 21 файл перенесены в новый каталог. Содержимое 19 Python-модулей, кроме главного диспетчера, не изменялось; их blob SHA сохранены.
- В `comment_editor_dispatcher.py` обновлён путь `EDITOR_DIR` на новый каталог.
- В `.github/workflows/comment-editor.yml` обновлены два пути запуска: главного диспетчера и модуля закрытия шлюза.
- В корневом `README.md` и `.github/workflows/README.md` обновлены ссылки на серверные модули.
- В README серверных модулей обновлены название каталога, дерево файлов и заголовок «Редактор комментариев».
- Импорты между Python-модулями не менялись: все модули остаются соседними файлами внутри переименованного каталога.

**Не изменялись:** логика, функции, алгоритмы, условия, порядок операций, JSON и Front Matter, `discussion_number`, имена GitHub GraphQL API и событие `editor-notify`. Workflow вручную не запускался.

**Проверка:** GitHub Compare подтвердил 21 переименование; у 19 Python-модулей изменения содержимого отсутствуют. Изменения остальных файлов ограничены путями и заголовком README. Новые файлы повторно прочитаны из `main`; старый каталог возвращает HTTP 404.

**Коммиты сайта:** `f9aa457284008313fba7715363e2a2c24d7967a3`, `128d89c35c10dee0576a2520cc6e095f4f1c4e8a`.

### Этапы 4–6 — дополнительные согласованные исправления и итоговая статическая сверка — 2027-01-02

**Внутренние идентификаторы рабочего репозитория:**
- В `_actions/comment_editor_dispatcher.py` префикс логов `[discussions_editor]` заменён на `[comment_editor_dispatcher]`; в шаблоне commit message `Discussions Editor` заменено на `Comment Editor`. Commit: `3500fd6a53a35fd261a06bd611c9e3e0ef6ab9eb`.
- В `publication_dispatcher.py`, `publication_analyzer.py` и `publication_processor.py` префиксы логов приведены к именам модулей: `[publication_dispatcher]`, `[publication_analyzer]`, `[publication_processor]`. Классы исключений переименованы в `PublicationAnalyzerError` и `PublicationProcessorError` с обновлением всех импортов и использований. Commits: `87c701dd44999aa27659fdb3822d685649a2c19b`, `3032f724eef02ebb0eacdcb159830602eed7876b`, `efe68ea606332935031c70752ef45d382ad9ebe7`.
- В серверном диспетчере сайта `LOGGER_NAME` изменён на `comment_editor`. Commit: `c1ed674036c0d4e20ca04ef53d13ac53d0cc4202`.
- В модулях Format префикс диагностических сообщений `[dee_format_comment]` заменён на `[ce_format_comment]`. Commits: `0774c218e63ee1090d227f7b15b5fd2399501b71`, `4de865c938985c54d3d9a070a51a294d2151d0e6`.
- В трёх клиентских JS-модулях функция `initDiscussionsEditor` переименована в `initCommentEditor`; все места вызова обновлены. Commits: `7b9b9df9d9330c4d00d5399c0b3dc97fde3d5005`, `cf5f3bca8c3e0f471dee54acb3fbee35b4235a2d`, `7f3f301db011907053019327a8d830566f2af4de`.

**Документация и описания:**
- В `docs/EDITOR.md` обновлён путь к YAML-настройкам `comment-editor-{teacher}.yml`. Commit: `dc922eba8255896fd2622771c3cdb9e268646aad`.
- В `docs/WORKFLOW.md` обновлены название системы, URL страницы и инструкция Service. Commits: `fcaa63dc62324b5aeee38d83405de27d7b58eefd`, `df21db888f4265a6d86485b187216cb24061c700`.
- В `docs/SERVICE.md` исправлен путь клиентского модуля и описание фактической загрузки списка и предпросмотра. Commit: `025a07768349e5391b0190ba1998effc818f4656`.
- В `_includes/comment-editor.liquid` исправлено описание Service. Commit: `ecf0b951c449bafefa0202392cda542fa843174e`.
- В `ROADMAP.md` и `CONTRIBUTING.md` обновлены названия продукта; в корневом `README.md` исправлена подпись ссылки на серверный каталог. Commits: `3f13fbbdd3f7d0369b384dfe195dda409688a5d4`, `5280c452c7f6a69c5e7e9d9cff112727005f8bc7`, `e3c9c65c2a9298112322097b52e064d462bc71e4`.
- В workflow обновлены отображаемые названия шагов. Commits: `35e7afe6abcd9972ade2db56d21e2b528d4aa1d4`, `a68b18461908e0cd1c61c29489c29d9c17bb20ca`.
- В документации workflow указано использование общей concurrency group. Commit: `5b645aef13df1b732f62d9fb9a881e18ef5cd3f4`.
- В `.github/workflows/comment-publication.yml` группа concurrency изменена с `comment-publication-dispatcher` на общую `comment-editor-dispatcher`, чтобы два workflow не запускали общий диспетчер публикации параллельно. Commit: `c48c377c5fc94fd6690c04e8520e831897e6b4e0`.

**Проверка:** актуальные файлы повторно прочитаны из GitHub. Compare подтвердил, что в рабочем репозитории изменения ограничены указанными строками документации, названиями шагов, логами, именами исключений и общей concurrency group. В репозитории сайта изменения ограничены названиями функции, logger name, диагностическими префиксами и текстом инструкции Service. Старые внутренние идентификаторы в проверенных файлах отсутствуют. Все импорты классов исключений и вызовы `initCommentEditor` сопоставлены с актуальными определениями.

**Статус функциональной проверки:** статическая проверка выполнена. Python/JavaScript tests, workflows, build и публикация не запускались. Успешное выполнение операций в реальном GitHub Actions этим не подтверждено.

**Сравнение коммитов:**
- Editor repo: от `730e79d56ec33aac5f25f2ac125d43ba6a54c031` до `df21db888f4265a6d86485b187216cb24061c700`: 15 коммитов, 13 изменённых файлов.
- Сайт: от `d2386aa4a76fe5b6385fe138943c6c61ceb785f7` до `7f3f301db011907053019327a8d830566f2af4de`: 7 коммитов, 7 изменённых файлов.

### Дополнительные согласованные продуктовые формулировки и исправления связей — 2027-01-02

**Пользовательские формулировки «Редактор комментариев»:**
- В семи файлах сайта исправлены согласованные падежные формы «Редактора дискуссий» / «Редактору дискуссий» на «Редактора комментариев» / «Редактору комментариев». Файлы: `_pages/comment-editor.md`, `_includes/comment-editor.liquid`, `assets/js/comment-editor/README.md`, `01-editor-notify.js`, `02-editor-auth.js`, `03-editor-form.js`, `07-editor-submit.js`. Commits: `eea94f80253220aaa4833748ce390a138cadc0dd`, `bb741f06628e7f6ab33e21526ec4c5528f409c66`, `5d0812f06a04b616cbd8da07ef6231ffb6f314ce`, `fcad317ce9529efe55e56fef0a219b71435f5a1a`, `21fa013a02d64356e3e1a4ba7f9dc19568fea9e1`, `865f51c39d38dedb837461ab6bc68a192e904703`, `f84962828ad643629228daa5641e0f7ba95034f1`.
- В трёх серверных модулях сайта обновлены четыре текстовых упоминания продукта: два в `comment_editor_dispatcher.py`, по одному в `ce_request_parser.py` и `ce_gate_closer.py`. Commits: `1aa4419`, `a4f78fd`, `fea3911`.
- В `ce_gate_closer.py` строка commit message `Complete Discussions Editor {request_file}` заменена на `Complete Comment Editor {request_file}`. Commit: `212d85187b003a226458dd0d4977b894e7805a0e`.

**Исправления, выявленные статической проверкой:**
- В `.github/workflows/comment-editor.yml` рабочего репозитория исправлен путь запуска диспетчера публикации на существующий `_actions/publication_dispatcher.py`. Commit: `fff257392a46a3900379006a9d11612b9f19aa5c`.
- В `ce_format_comment.py` сайта исправлен префикс поиска настроек на `comment-editor-`, соответствующий актуальным YAML-файлам. Commit: `d2386aa4a76fe5b6385fe138943c6c61ceb785f7`.
- В корневом `README.md` рабочего репозитория исправлена ссылка на `_actions/comment_editor/README.md`. Commit: `730e79d56ec33aac5f25f2ac125d43ba6a54c031`.

**Проверка:** все перечисленные файлы повторно прочитаны из `main`; Compare подтвердил изменения только в согласованных файлах и строках. Старые формулировки в проверенных местах отсутствуют. Workflow и публикация вручную не запускались.

**Дополнительная проверка README и автоматического Deploy:**
- Структура корневого README Редактора сверена с README Конструктора комментариев в режиме чтения. Состав и порядок основных разделов совпадают; содержательные различия соответствуют назначению двух проектов. Репозиторий Конструктора не изменялся.
- Для последнего проверенного коммита сайта `7f3f301db011907053019327a8d830566f2af4de` автоматически запущен Deploy Jekyll site with Preprocessing, run #3701; завершился успешно. Ручных запусков workflow Редактора не было.
- GitHub Actions не предоставляет доступ к API секретов и переменных через используемое подключение. Наличие и значения секретов не проверялись и не изменялись; соответствующий пункт Этапа 4 оставлен незавершённым.
