# systemd-tmpfiles

> Maak vluchtige en tijdelijke bestanden en mappen aan, verwijder en ruim ze op.
> Dit commando wordt bij het opstarten automatisch door systemd-services aangeroepen en handmatig uitvoeren is meestal niet nodig.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-tmpfiles.html>.

- Maak bestanden en mappen aan zoals in de configuratie is opgegeven:

`sudo systemd-tmpfiles --create`

- Maak alleen bestanden en mappen aan die overeenkomen met een specifiek padvoorvoegsel:

`sudo systemd-tmpfiles --create --prefix {{/var/log/journal}}`

- Ruim bestanden en mappen op waarvoor leeftijdsparameters zijn geconfigureerd:

`sudo systemd-tmpfiles --clean`

- Verwijder bestanden en mappen zoals in de configuratie is opgegeven:

`sudo systemd-tmpfiles --remove`

- Pas bewerkingen toe voor gebruikersspecifieke configuraties:

`sudo systemd-tmpfiles --create --user`

- Voer regels uit die voor vroege opstart zijn gemarkeerd:

`sudo systemd-tmpfiles --create --boot`
