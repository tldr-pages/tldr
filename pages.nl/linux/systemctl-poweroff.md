# systemctl-poweroff

> Schakel het systeem uit.
> Zie ook: `poweroff`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#poweroff>.

- Schakel het systeem uit:

`systemctl poweroff`

- Schakel het systeem direct uit zonder services te vragen netjes te stoppen:

`systemctl poweroff {{[-f|--force]}}`

- Schakel het systeem direct uit zonder meldingen naar ingelogde gebruikers te sturen:

`systemctl poweroff {{[-f|--force]}} --no-wall`
