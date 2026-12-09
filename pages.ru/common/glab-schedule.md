# glab schedule

> Управлять расписаниями конвейеров CI/CD GitLab.
> Больше информации: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/schedule/_index.md>.

- Показать расписания конвейеров текущего репозитория:

`glab schedule list`

- Показать расписания конвейеров конкретного репозитория:

`glab schedule list {{[-R|--repo]}} {{владелец}}/{{репозиторий}}`

- Создать новое расписание конвейера:

`glab schedule create --cron "{{шаблон_cron}}" --description "{{описание}}" --ref "{{ветка}}"`

- Создать расписание конвейера с переменными:

`glab schedule create --cron "{{шаблон_cron}}" --description "{{описание}}" --ref "{{ветка}}" --variable "{{ключ}}:{{значение}}"`

- Запустить расписание конвейера немедленно:

`glab schedule run {{идентификатор_расписания}}`

- Обновить интервал cron расписания конвейера:

`glab schedule update {{идентификатор_расписания}} --cron "{{шаблон_cron}}"`

- Включить или отключить расписание конвейера:

`glab schedule update {{идентификатор_расписания}} --active={{true|false}}`

- Удалить расписание конвейера:

`glab schedule delete {{идентификатор_расписания}}`
