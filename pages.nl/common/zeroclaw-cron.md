# zeroclaw cron

> Beheer geplande taken voor ZeroClaw.
> Meer informatie: <https://github.com/zeroclaw-labs/zeroclaw#quick-start>.

- Toon alle geplande taken:

`zeroclaw cron list`

- Voeg een nieuwe geplande taak toe met een cron-expressie:

`zeroclaw cron add "{{* * * * *}}" "{{commando}}"`

- Voeg een eenmalige vertraagde taak toe:

`zeroclaw cron once {{30m|1h|1d|...}} "{{commando}}"`

- Verwijder een geplande taak:

`zeroclaw cron remove {{taak_id}}`

- Pauzeer een geplande taak:

`zeroclaw cron pause {{taak_id}}`

- Hervat een gepauzeerde taak:

`zeroclaw cron resume {{taak_id}}`

- Toon de help:

`zeroclaw cron {{[-h|--help]}}`
