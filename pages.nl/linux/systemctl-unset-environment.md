# systemctl unset-environment

> Verwijder een of meer omgevingsvariabelen van de servicemanager.
> Dit maakt het effect van `systemctl set-environment` ongedaan.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#unset-environment%20VARIABLE%E2%80%A6>.

- Verwijder één omgevingsvariabele:

`systemctl unset-environment {{variabele}}`

- Verwijder meerdere omgevingsvariabelen tegelijk:

`systemctl unset-environment {{variabele1 variabele2 ...}}`

- Verwijder een omgevingsvariabele in de gebruikersservicemanager:

`systemctl unset-environment {{variabele}} --user`
