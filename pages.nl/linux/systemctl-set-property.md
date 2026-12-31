# systemctl set-property

> Stel de opgegeven eenheidseigenschappen in tijdens runtime.
> Zie ook: `systemctl revert`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#set-property%20UNIT%20PROPERTY=VALUE%E2%80%A6>.

- Stel een eigenschap in voor een draaiende service:

`systemctl set-property {{eenheid}} {{eigenschap}}={{waarde}}`

- Stel meerdere eigenschappen tegelijk in:

`systemctl set-property {{eenheid}} {{eigenschap_1=waarde_1 eigenschap_2=waarde_2 ...}}`

- Stel een eigenschap alleen in voor de huidige runtime-sessie (niet permanent):

`systemctl set-property {{eenheid}} {{eigenschap}}={{waarde}} --runtime`

- Zet een eigenschap terug naar de standaardwaarde:

`systemctl set-property {{eenheid}} {{eigenschap}}=`

- Zet meerdere eigenschappen terug naar hun standaardwaarden:

`systemctl set-property {{eenheid}} {{eigenschap_1= eigenschap_2= ...}}`
