# pueue follow

> Volg de uitvoer van een momenteel draaiende taak.
> Zie ook: `pueue log`.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Volg de uitvoer van een taak (`stdout` + `stderr`):

`pueue follow {{taak_id}}`

- Volg `stderr` van een taak:

`pueue follow --err {{taak_id}}`
