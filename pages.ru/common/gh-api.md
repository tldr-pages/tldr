# gh api

> Выполнять аутентифицированные HTTP-запросы к API GitHub и выводить ответ.
> Больше информации: <https://cli.github.com/manual/gh_api>.

- Показать релизы для текущего репозитория в формате JSON:

`gh api repos/:owner/:repo/releases`

- Создать реакцию для определённой задачи:

`gh api {{[-H|--header]}} {{Accept:application/vnd.github.squirrel-girl-preview+json}} {{[-f|--raw-field]}} '{{content=+1}}' {{repos/:owner/:repo/issues/123/reactions}}`

- Показать результат GraphQL-запроса в формате JSON:

`gh api graphql {{[-F|--field]}} {{name=':repo'}} {{[-f|--raw-field]}} '{{query}}'`

- Отправить запрос, используя пользовательский HTTP-метод:

`gh api {{[-X|--method]}} {{POST}} {{конечная_точка}}`

- Включить заголовки HTTP-ответа в вывод:

`gh api {{[-i|--include]}} {{конечная_точка}}`

- Не выводить тело ответа:

`gh api --silent {{конечная_точка}}`

- Отправить запрос к определённому серверу GitHub Enterprise:

`gh api --hostname {{github.example.com}} {{конечная_точка}}`

- Показать справку подкоманды:

`gh api --help`
