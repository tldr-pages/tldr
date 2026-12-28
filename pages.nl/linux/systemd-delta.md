# systemd-delta

> Zoek overschreven systemd-gerelateerde configuratiebestanden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-delta.html>.

- Toon alle overschreven configuratiebestanden:

`systemd-delta`

- Toon alleen bestanden van specifieke typen (kommagescheiden lijst):

`systemd-delta {{[-t|--type]}} {{masked|equivalent|redirected|overridden|extended|unchanged}}`

- Toon alleen bestanden waarvan het pad met het opgegeven voorvoegsel begint (Opmerking: een voorvoegsel is een map met submappen met systemd-configuratiebestanden):

`systemd-delta {{/etc|/run|/usr/lib|...}}`

- Beperk het zoekpad verder door een achtervoegsel toe te voegen (het voorvoegsel is optioneel):

`systemd-delta {{voorvoegsel}}/{{tmpfiles.d|sysctl.d|systemd/system|...}}`
