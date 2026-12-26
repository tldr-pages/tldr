# opencode mcp

> Управлять серверами MCP (Model Context Protocol).
> Больше информации: <https://opencode.ai/docs/cli#mcp>.

- Показать серверы MCP и их статус:

`opencode mcp list`

- Добавить сервер MCP в интерактивном режиме:

`opencode mcp add`

- Авторизоваться на сервере MCP с поддержкой OAuth:

`opencode mcp auth {{имя_сервера}}`

- Удалить учётные данные OAuth для сервера MCP:

`opencode mcp logout {{имя_сервера}}`

- Отладить OAuth-соединение для сервера MCP:

`opencode mcp debug {{имя_сервера}}`

- Показать справку:

`opencode mcp {{[-h|--help]}}`
