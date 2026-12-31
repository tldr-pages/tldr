# systemctl-halt

> Sluit het systeem af en zet het stil (stop de OS-kernel maar houd de hardware aan).
> Zie ook: `halt`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#halt>.

- Zet het systeem stil:

`systemctl halt`

- Zet het systeem direct stil zonder services te vragen netjes te stoppen:

`systemctl halt {{[-f|--force]}}`

- Zet het systeem direct stil zonder meldingen naar ingelogde gebruikers te sturen:

`systemctl halt {{[-f|--force]}} --no-wall`

- Zet het systeem direct stil zonder processen te beëindigen of bestandssystemen af te koppelen (gevaarlijk, kan tot gegevensverlies leiden):

`systemctl halt {{[-ff|--force --force]}}`

- Plan een stilzetting op een specifiek tijdstip (bijv. 23:00):

`systemctl halt --when 23:00`

- Plan een stilzetting na een bepaalde duur (bijv. 2 uur):

`systemctl halt --when +2h`

- Annuleer een geplande stilzetting:

`systemctl halt --when cancel`
