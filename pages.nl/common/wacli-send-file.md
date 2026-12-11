# wacli send file

> Verstuur een bestand (afbeelding, video, audio of document) via WhatsApp.
> Zie ook: `wacli send text`.
> Meer informatie: <https://wacli.sh/send.html>.

- Verstuur een bestand naar een telefoonnummer:

`wacli send file --to {{telefoonnummer}} --file {{pad/naar/bestand}}`

- Verstuur een bestand naar een specifieke JID:

`wacli send file --to {{telefoonnummer}}@s.whatsapp.net --file {{pad/naar/bestand}}`

- Verstuur een bestand met een aangepaste time-out:

`wacli send file --to {{telefoonnummer}} --file {{pad/naar/bestand}} --timeout {{10m}}`
