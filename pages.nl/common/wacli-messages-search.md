# wacli messages search

> Zoek WhatsApp-berichten met zoeken in de volledige tekst.
> Zie ook: `wacli messages list`, `wacli messages show`.
> Meer informatie: <https://wacli.sh/messages.html>.

- Zoek berichten in een specifieke chat:

`wacli messages search "{{zoekopdracht}}" --chat {{telefoonnummer}}@s.whatsapp.net --json`

- Zoek berichten van een specifieke afzender:

`wacli messages search "{{zoekopdracht}}" --from {{telefoonnummer}}@s.whatsapp.net --json`

- Zoek berichten na een specifieke datum:

`wacli messages search "{{zoekopdracht}}" --chat {{telefoonnummer}}@s.whatsapp.net --after {{2026-01-28}} --json`

- Zoek berichten van een specifiek type:

`wacli messages search "{{zoekopdracht}}" --type {{image|video|audio|document}} --json`

- Zoek berichten met een limiet op het aantal resultaten:

`wacli messages search "{{zoekopdracht}}" --chat {{telefoonnummer}}@s.whatsapp.net --limit {{10}} --json`
