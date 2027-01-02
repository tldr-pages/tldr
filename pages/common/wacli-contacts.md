# wacli contacts

> Search WhatsApp contacts and manage local aliases and tags.
> Some subcommands such as `search` and `show` have their own usage documentation.
> More information: <https://wacli.sh/contacts.html>.

- Search for contacts by name:

`wacli contacts search "{{name}}"`

- Display details of a contact:

`wacli contacts show --jid {{phone_number}}@s.whatsapp.net`

- Set a local alias for a contact:

`wacli contacts alias set --jid {{phone_number}}@s.whatsapp.net --alias "{{alias}}"`

- Remove a local alias from a contact:

`wacli contacts alias rm --jid {{phone_number}}@s.whatsapp.net`

- Add a local tag to a contact:

`wacli contacts tags add --jid {{phone_number}}@s.whatsapp.net --tag "{{tag}}"`
