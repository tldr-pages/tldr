# gh auth

> Аутентифицироваться на хосте GitHub.
> Больше информации: <https://cli.github.com/manual/gh_auth>.

- Авторизоваться с интерактивным запросом:

`gh auth login`

- Авторизоваться с токеном из `stdin` (созданным на <https://github.com/settings/tokens>):

`echo {{ваш_токен}} | gh auth login --with-token`

- Проверить, авторизованы ли вы:

`gh auth status`

- Выйти:

`gh auth logout`

- Авторизоваться на конкретном GitHub Enterprise Server:

`gh auth login {{[-h|--hostname]}} {{github.example.com}}`

- Обновить сессию, чтобы убедиться, что учётные данные имеют корректные минимальные области видимости (удаляет дополнительные области видимости, запрошенные ранее):

`gh auth refresh`

- Расширить области видимости разрешений:

`gh auth refresh {{[-s|--scopes]}} {{repo,admin:repo_hook,admin:org,admin:public_key,admin:org_hook,...}}`
