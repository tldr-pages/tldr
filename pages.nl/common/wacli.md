# wacli

> WhatsApp-commandoregelclient voor het versturen van berichten en het beheren van chats en contacten.
> Sommige subcommando's zoals `auth`, `sync`, enz. hebben hun eigen documentatie.
> Meer informatie: <https://wacli.sh/>.

- Authenticeer via een QR-code:

`wacli auth`

- Synchroniseer berichten eenmalig en sluit af:

`wacli sync --once`

- Verstuur een tekstbericht naar een telefoonnummer:

`wacli send text --to {{telefoonnummer}} --message "{{bericht}}"`

- Toon berichten uit een specifieke chat:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --json`

- Toon alle chats:

`wacli chats list --json`

- Zoek contacten op naam:

`wacli contacts search "{{naam}}" --json`

- Voer diagnostiek uit op de opslag:

`wacli doctor`

- Toon de versie:

`wacli version`
