# himalaya

> CLI to manage emails.
> More information: <https://github.com/pimalaya/himalaya>.

- Check that the default account configuration works:

`himalaya account check`

- List the mailboxes of the default account:

`himalaya mailbox list`

- List the envelopes of the inbox, most recent first:

`himalaya envelope list`

- List the envelopes of a specific mailbox:

`himalaya envelope list {{[-m|--mailbox]}} {{mailbox_name}}`

- Read a message:

`himalaya message read {{message_id}}`

- Send a message with an attachment:

`himalaya message compose --send {{[-t|--to]}} {{recipient@example.com}} {{[-s|--subject]}} "{{subject}}" --body "{{text}}" --attach {{path/to/file}}`

- Reply to a message:

`himalaya message reply --send {{message_id}} --body "{{text}}"`

- Download the attachments of a message to a directory:

`himalaya attachment download {{message_id}} {{[-d|--dir]}} {{path/to/directory}}`
