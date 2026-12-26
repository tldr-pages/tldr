# pueue edit

> Bewerk het commando of pad van een opgeslagen of in de wachtrij geplaatste taak.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Bewerk een taak, zie `pueue status` om de taak-ID te achterhalen:

`pueue edit {{taak_id}}`

- Bewerk het pad van waaruit een taak wordt uitgevoerd:

`pueue edit {{taak_id}} --path`

- Bewerk een commando met de opgegeven editor:

`EDITOR={{nano}} pueue edit {{taak_id}}`
