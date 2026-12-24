# systemd-creds

> Toon, versleutel en ontsleutel service-inloggegevens.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-creds.html>.

- Versleutel een bestand en stel een specifieke naam in:

`systemd-creds encrypt --name {{naam}} {{pad/naar/invoerbestand}} {{pad/naar/uitvoer}}`

- Ontsleutel het bestand weer:

`systemd-creds decrypt {{pad/naar/invoerbestand}} {{pad/naar/uitvoerbestand}}`

- Versleutel tekst vanuit `stdin`:

`echo -n {{tekst}} | systemd-creds encrypt --name {{naam}} - {{pad/naar/uitvoer}}`

- Versleutel de tekst en voeg deze toe aan het `.service`-bestand (de inloggegevens zijn beschikbaar in `$CREDENTIALS_DIRECTORY`):

`echo -n {{tekst}} | systemd-creds encrypt --name {{naam}} --pretty - - >>{{service}}`

- Maak een inloggegeven aan dat alleen geldig is tot het opgegeven tijdstip:

`systemd-creds encrypt --not-after "{{tijdstempel}}" {{pad/naar/invoerbestand}} {{pad/naar/uitvoerbestand}}`
