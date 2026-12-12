# pueue restart

> Herstart taken.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Herstart een specifieke taak:

`pueue restart {{taak_id}}`

- Herstart meerdere taken tegelijk en start ze direct (niet in de wachtrij zetten):

`pueue restart {{[-k|--immediately]}} {{taak_id}} {{taak_id}}`

- Herstart een specifieke taak vanuit een ander pad:

`pueue restart --edit-path {{taak_id}}`

- Bewerk een commando voordat het wordt herstart:

`pueue restart {{[-e|--edit]}} {{taak_id}}`

- Herstart een taak ter plekke (zonder deze als aparte taak in de wachtrij te zetten):

`pueue restart {{[-i|--in-place]}} {{taak_id}}`

- Herstart alle mislukte taken en sla ze op (stash):

`pueue restart {{[-a|--all-failed]}} --stashed`
