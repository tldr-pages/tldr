# glab variable

> Управлять переменными проекта или группы GitLab.
> Больше информации: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/variable/_index.md>.

- Показать переменные текущего проекта:

`glab variable list`

- Показать переменные конкретной группы GitLab:

`glab variable list {{[-g|--group]}} {{имя_группы}}`

- Показать значение конкретной переменной:

`glab variable get {{ключ}}`

- Установить переменную проекта:

`glab variable set {{ключ}} "{{значение}}"`

- Установить маскированную и защищённую переменную для конкретной области окружения:

`glab variable set {{ключ}} "{{значение}}" {{[-m|--masked]}} {{[-p|--protected]}} {{[-s|--scope]}} "{{область}}"`

- Установить переменную с конкретным типом (по умолчанию `env_var`):

`glab variable set {{ключ}} "{{значение}}" {{[-t|--type]}} {{env_var|file}}`

- Экспортировать переменные проекта в формате `KEY=VALUE`:

`glab variable export {{[-F|--output]}} env`

- Удалить переменную проекта:

`glab variable delete {{ключ}}`
