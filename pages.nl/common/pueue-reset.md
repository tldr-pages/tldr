# pueue reset

> Beëindig alles en reset.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Beëindig alle taken en verwijder alles (logs, status, groepen, taak-ID's):

`pueue reset`

- Beëindig alle taken en hun kindprocessen, en reset alles:

`pueue reset --children`

- Reset zonder om bevestiging te vragen:

`pueue reset {{[-f|--force]}}`
