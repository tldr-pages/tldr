# systemd-analyze calendar

> Normaliseer kalenderexpressies en toon wanneer ze het eerstvolgende keer aflopen.
> Accepteert dezelfde expressies als `OnCalendar=` in systemd-timers.
> Zie ook: `systemctl list-timers`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20calendar%20EXPRESSION...>.

- Toon de genormaliseerde vorm van een expressie en wanneer deze de volgende keer afloopt:

`systemd-analyze calendar "{{Mon..Fri *-*-* 09:00}}"`

- Controleer een verkorte expressie:

`systemd-analyze calendar {{minutely|hourly|daily|weekly|monthly|...}}`

- Toon de volgende 5 keer dat een expressie afloopt:

`systemd-analyze calendar --iterations 5 "{{*-*-* 00:00:00}}"`

- Toon wanneer een expressie afloopt na een opgegeven tijdstip:

`systemd-analyze calendar --base-time "{{2027-01-01 00:00:00}}" "{{expressie}}"`

- Controleer meerdere expressies tegelijk:

`systemd-analyze calendar "{{expressie1}}" "{{expressie2}}"`
