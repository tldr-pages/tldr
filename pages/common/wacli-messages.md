# wacli messages

> List, search, inspect, and export locally stored WhatsApp messages.
> Some subcommands such as `list`, `search`, etc. have their own usage documentation.
> More information: <https://wacli.sh/messages.html>.

- List recent messages from a chat with a result limit:

`wacli messages list --chat {{chat_jid}} --limit {{20}}`

- Search stored messages by keyword:

`wacli messages search "{{query}}"`

- Display a specific message:

`wacli messages show --chat {{chat_jid}} --id {{message_id}}`

- Display messages before and after a specific message:

`wacli messages context --chat {{chat_jid}} --id {{message_id}} --before {{3}} --after {{3}}`

- Export messages from a chat to a JSON file:

`wacli messages export --chat {{chat_jid}} --output {{path/to/messages.json}}`
