# pueue enqueue

> Zet opgeslagen (stashed) taken in de wachtrij.
> Zie ook: `pueue stash`.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Zet meerdere opgeslagen taken tegelijk in de wachtrij:

`pueue enqueue {{taak_id}} {{taak_id}}`

- Zet een opgeslagen taak na 60 seconden in de wachtrij:

`pueue enqueue {{[-d|--delay]}} 60 {{taak_id}}`

- Zet een opgeslagen taak volgende woensdag in de wachtrij:

`pueue enqueue {{[-d|--delay]}} wednesday {{taak_id}}`

- Zet een opgeslagen taak na vier maanden in de wachtrij:

`pueue enqueue {{[-d|--delay]}} "4 months" {{taak_id}}`

- Zet een opgeslagen taak op 2021-02-19 in de wachtrij:

`pueue enqueue {{[-d|--delay]}} 2021-02-19 {{taak_id}}`

- Toon alle beschikbare datum-/tijdnotaties:

`pueue enqueue {{[-h|--help]}}`
