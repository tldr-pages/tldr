# systemctl hibernate

> Zet het systeem in hibernatie door de huidige status naar schijf op te slaan en uit te schakelen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#hibernate>.

- Zet het systeem direct in hibernatie:

`systemctl hibernate`

- Forceer hibernatie, ook als er inhibitors aanwezig zijn:

`systemctl hibernate {{[-f|--force]}}`

- Zet het systeem in hibernatie zonder een bericht naar ingelogde gebruikers te sturen:

`systemctl hibernate --no-wall`
