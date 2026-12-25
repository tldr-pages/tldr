# systemd-sysusers

> Maak systeemgebruikers en -groepen aan.
> Als het configuratiebestand niet is opgegeven, worden bestanden in de `sysusers.d`-mappen gebruikt.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-sysusers.html>.

- Maak gebruikers en groepen aan vanuit een specifiek configuratiebestand:

`systemd-sysusers {{pad/naar/bestand}}`

- Simuleer het verwerken van configuratiebestanden en toon wat er zou gebeuren:

`systemd-sysusers --dry-run {{pad/naar/bestand}}`

- Toon de inhoud van alle configuratiebestanden (vóór elk bestand wordt de naam als commentaar getoond):

`systemd-sysusers --cat-config`

- Maak gebruikers aan op basis van de bestanden uit het vorige commando:

`systemd-sysusers`
