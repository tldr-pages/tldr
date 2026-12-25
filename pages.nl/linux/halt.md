# halt

> Zet het systeem stil.
> Meer informatie: <https://manned.org/halt>.

- Zet het systeem stil:

`halt`

- Schakel het systeem uit (hetzelfde als `poweroff`):

`halt {{[-p|--poweroff]}}`

- Herstart het systeem (hetzelfde als `reboot`):

`halt --reboot`

- Zet direct stil zonder contact op te nemen met de systeembeheerder:

`halt {{[-f|--force]}}`

- Schrijf de wtmp-afsluitregistratie zonder het systeem stil te zetten:

`halt {{[-w|--wtmp-only]}}`
