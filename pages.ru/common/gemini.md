# gemini

> Запускать интерактивный промпт с Gemini AI.
> Больше информации: <https://geminicli.com/docs/cli/cli-reference/>.

- Запустить REPL-сессию для интерактивного общения:

`gemini`

- Отправить вывод другой команды в Gemini и немедленно выйти:

`{{echo "Summarize the history of Rome"}} | gemini {{[-p|--prompt]}} -`

- Использовать определённую модель (по умолчанию: auto-gemini-3):

`gemini {{[-m|--model]}} {{имя_модели}}`

- Запустить внутри контейнера-песочницы:

`gemini {{[-s|--sandbox]}}`

- Выполнить промпт, затем остаться в интерактивном режиме:

`gemini {{[-i|--prompt-interactive]}} "{{Give me an example of recursion in Python}}"`

- Задать режим одобрения для вызовов инструментов:

`gemini --approval-mode {{default|auto_edit|yolo|plan}}`

- Возобновить сессию (по умолчанию «latest»; принимает порядковый номер или UUID):

`gemini {{[-r|--resume]}} {{latest|index|session_id}}`
