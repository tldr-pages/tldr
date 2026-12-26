# systemctl reload-or-restart

> Herlaad `systemd`-eenheid/eenheden, anders worden ze herstart.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#reload-or-restart%20PATTERN%E2%80%A6>.

- Herlaad of herstart een eenheid:

`systemctl reload-or-restart {{eenheid}}`

- Herlaad of herstart meerdere eenheden die overeenkomen met een patroon:

`systemctl reload-or-restart {{patroon}}`

- Voer het commando uit zonder te wachten tot de bewerking is voltooid:

`systemctl reload-or-restart {{eenheid}} --no-block`

- Pas het commando alleen toe op gebruikerseenheden:

`systemctl reload-or-restart {{eenheid}} --user`
