# dnf module

> Beheer pakketmodulariteit.
> Meer informatie: <https://dnf.readthedocs.io/en/latest/command_ref.html#module-command>.

- Bekijk het modulariteitsoverzicht:

`dnf module list`

- Bekijk de modulariteit van een specifiek programma:

`dnf module list {{pakketnaam}}`

- Schakel een pakket in:

`sudo dnf module enable {{pakketnaam}}:{{stream}}`

- Schakel een specifieke versie in en installeer deze:

`dnf module install {{pakketnaam}}:{{stream}}`
