# systemctl reenable

> Schakel een of meer eenheden opnieuw in.
> Gebruikt wanneer de targets van een service veranderen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#reenable%20UNIT%E2%80%A6>.

- Schakel een eenheid opnieuw in en herstel de standaard symlinks:

`systemctl reenable {{eenheid}}`

- Schakel meerdere eenheden tegelijk opnieuw in:

`systemctl reenable {{eenheid1 eenheid2 ...}}`

- Schakel een eenheid opnieuw in en start deze direct:

`systemctl reenable {{eenheid}} --now`
