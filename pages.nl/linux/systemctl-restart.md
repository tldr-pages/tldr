# systemctl restart

> Stop en start daarna een of meer systemd-eenheden.
> Kan in plaats van `systemctl start` worden gebruikt op een gestopte eenheid, maar `start` is veiliger, zodat een draaiende eenheid niet per ongeluk wordt herstart.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#restart%20PATTERN%E2%80%A6>.

- Herstart een eenheid:

`systemctl restart {{eenheid}}`

- Herstart meer dan een eenheid:

`systemctl restart {{eenheid1 eenheid2 ...}}`

- Herstart een gebruikerseenheid:

`systemctl restart {{eenheid}} --user`
