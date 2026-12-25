# systemctl set-environment

> Stel een of meer omgevingsvariabelen van de servicemanager in.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#set-environment%20VARIABLE=VALUE%E2%80%A6>.

- Stel één omgevingsvariabele in:

`systemctl set-environment {{variabele}} {{waarde}}`

- Stel meerdere omgevingsvariabelen tegelijk in:

`systemctl set-environment {{variabele1 waarde1 variabele2 waarde2 ...}}`

- Stel een omgevingsvariabele in voor de gebruikersservicemanager:

`systemctl set-environment {{variabele}} {{waarde}} --user`
