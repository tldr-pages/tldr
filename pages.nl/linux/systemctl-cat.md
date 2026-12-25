# systemctl cat

> Toon de volledige inhoud van eenheidsbestanden zoals systemd ze ziet.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#cat%20PATTERN%E2%80%A6>.

- Toon de inhoud en het absolute pad van een eenheidsbestand:

`systemctl cat {{eenheid}}`

- Toon de inhoud van meerdere eenheidsbestanden:

`systemctl cat {{eenheid1 eenheid2 ...}}`

- Toon de inhoud van een eenheidsbestand voor een sjabloon:

`systemctl cat {{sjabloon@}}`

- Toon de inhoud van een gebruikerseenheidsbestand:

`systemctl cat {{eenheid}} --user`
