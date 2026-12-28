# systemctl edit

> Bewerk systemd-eenheidsbestanden.
> Zie ook: `systemctl revert`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#edit%20UNIT%E2%80%A6>.

- Leg niet-destructief een overlay over een eenheidsbestand:

`sudo systemctl edit {{eenheidsbestand}}`

- Bewerk een eenheidsbestand:

`sudo systemctl edit {{eenheidsbestand}} {{[-l|--full]}}`

- Maak een nieuw eenheidsbestand aan:

`sudo systemctl edit {{eenheidsbestand}} {{[-lf|--full --force]}}`

- Leg een overlay over een gebruikerseenheidsbestand:

`systemctl edit {{eenheidsbestand}} --user`
