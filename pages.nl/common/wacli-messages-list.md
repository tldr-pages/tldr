# wacli messages list

> Toon berichten uit een WhatsApp-chat.
> Zie ook: `wacli messages search`, `wacli messages show`, `wacli messages context`.
> Meer informatie: <https://wacli.sh/messages.html>.

- Toon berichten uit een specifieke chat in JSON-formaat:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --json`

- Toon berichten die na een specifieke datum zijn ontvangen:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --after {{2026-01-28}} --json`

- Toon berichten die vóór een specifieke datum zijn ontvangen:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --before {{2026-01-28}} --json`

- Toon berichten binnen een datumbereik:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --after {{2026-01-01}} --before {{2026-01-31}} --json`

- Beperk het aantal resultaten:

`wacli messages list --chat {{telefoonnummer}}@s.whatsapp.net --limit {{10}} --json`
