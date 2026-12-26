# pueue stash

> Sla taken op (stash) om te voorkomen dat ze automatisch starten.
> Zie ook: `pueue start`, `pueue enqueue`.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Sla een taak in de wachtrij op:

`pueue stash {{taak_id}}`

- Sla meerdere taken tegelijk op:

`pueue stash {{taak_id}} {{taak_id}}`

- Start een opgeslagen taak direct:

`pueue start {{taak_id}}`

- Zet een taak in de wachtrij zodat deze wordt uitgevoerd wanneer voorgaande taken zijn voltooid:

`pueue enqueue {{taak_id}}`
