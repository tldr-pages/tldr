# choco outdated

> Проверять устаревшие пакеты с помощью Chocolatey.
> Больше информации: <https://docs.chocolatey.org/en-us/choco/commands/outdated/>.

- Показать список устаревших пакетов в табличном формате:

`choco outdated`

- Игнорировать закреплённые пакеты в выводе:

`choco outdated --ignore-pinned`

- Указать пользовательский источник для проверки пакетов:

`choco outdated {{[-s|--source]}} {{url_источника|псевдоним}}`

- Указать имя пользователя и пароль для аутентификации:

`choco outdated {{[-u|--user]}} {{имя_пользователя}} {{[-p|--password]}} {{пароль}}`
