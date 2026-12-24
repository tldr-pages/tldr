# wacli send text

> Verstuur een tekstbericht via WhatsApp.
> Zie ook: `wacli send file`.
> Meer informatie: <https://wacli.sh/send.html>.

- Verstuur een tekstbericht naar een telefoonnummer:

`wacli send text --to {{telefoonnummer}} --message "{{bericht}}"`

- Verstuur een tekstbericht naar een specifieke JID:

`wacli send text --to {{telefoonnummer}}@s.whatsapp.net --message "{{bericht}}"`

- Verstuur een tekstbericht met een aangepaste time-out:

`wacli send text --to {{telefoonnummer}} --message "{{bericht}}" --timeout {{10m}}`

- Verstuur een tekstbericht met een aangepast opslagpad:

`wacli send text --to {{telefoonnummer}} --message "{{bericht}}" --store {{pad/naar/opslag}}`
