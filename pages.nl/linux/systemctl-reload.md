# systemctl reload

> Herlaad de configuratie van een service zonder deze te herstarten.
> Dit herlaadt de service zelf (zoals Apache- of `nginx`-configuraties), niet het systemd-eenheidsbestand.
> Gebruik `systemctl daemon-reload` om eenheidsbestanden te herladen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#reload%20PATTERN%E2%80%A6>.

- Herlaad een service:

`systemctl reload {{nginx}}`

- Herlaad meerdere services:

`systemctl reload {{eenheid1 eenheid2 ...}}`

- Herlaad een service voor de huidige gebruiker:

`systemctl reload {{pipewire}} --user`
