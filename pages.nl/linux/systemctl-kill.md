# systemctl kill

> Stuur een signaal naar een of meer processen van een eenheid.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#kill%20PATTERN%E2%80%A6>.

- Stuur het signaal `SIGTERM` naar een eenheid om deze te beëindigen:

`systemctl kill {{eenheid}}`

- Stuur een specifiek signaal naar een eenheid:

`systemctl kill {{[-s|--signal]}} {{signaalnummer|signaalnaam}} {{eenheid}}`

- Stuur een `SIGHUP`-signaal alleen naar het hoofdproces van een eenheid:

`systemctl kill {{[-s|--signal]}} {{[1|SIGHUP]}} --kill-whom main {{eenheid}}`

- Toon alle beschikbare signalen:

`systemctl kill {{[-s|--signal]}} help`
