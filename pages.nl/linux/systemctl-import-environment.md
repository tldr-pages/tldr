# systemctl import-environment

> Importeer omgevingsvariabelen uit de shell in de omgeving van systemd.
> Zie ook: `systemctl show-environment`, `systemctl unset-environment`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#import-environment%20VARIABLE%E2%80%A6>.

- Importeer een variabele:

`systemctl import-environment {{variabele}}`

- Importeer meerdere variabelen:

`systemctl import-environment {{variabele_1 variabele_2 ...}}`

- Importeer variabelen voor gebruikersservices:

`systemctl import-environment {{variabele}} --user`
