# pueue

> Een taakbeheertool voor sequentiële en parallelle uitvoering van langlopende taken.
> Sommige subcommando's zoals `add` hebben hun eigen documentatie.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Voeg een commando toe aan de takenlijst:

`pueue add -- "{{commando}}"`

- Toon taken in de takenlijst:

`pueue status`

- Stuur gegevens naar de `stdin` van een taak:

`pueue send {{taak_id}} "{{hallo}}"`

- Bekijk de `stdout` en `stderr` van een taak, evenals basisinformatie over die taak:

`pueue log {{taak_id}}`

- Maak een taakgroep aan:

`pueue group --add {{groepsnaam}}`

- Beëindig een taak:

`pueue kill {{taak_id}}`

- Stel het maximale aantal parallelle taken in (taken in de wachtrij worden gestart zodat deze limiet wordt benut):

`pueue parallel {{aantal_parallelle_taken}}`

- Bewerk de commandoregel van een gestopte taak in de standaardeditor (zoals opgegeven door `$EDITOR`):

`pueue edit {{taak_id}}`
