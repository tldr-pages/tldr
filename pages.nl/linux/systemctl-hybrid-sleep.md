# systemctl hybrid-sleep

> Zet het systeem in hybride slaapstand, die suspend-to-RAM en hibernatie combineert.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#hybrid-sleep>.

- Zet het systeem direct in hybride slaapstand:

`systemctl hybrid-sleep`

- Forceer hybride slaapstand, ook als er inhibitors aanwezig zijn:

`systemctl hybrid-sleep {{[-f|--force]}}`

- Zet het systeem in hybride slaapstand zonder een wall-bericht naar ingelogde gebruikers te sturen:

`systemctl hybrid-sleep --no-wall`
