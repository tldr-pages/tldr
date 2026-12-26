# vagrant upload

> Upload bestanden en mappen van de host naar de gastmachine.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/upload>.

- Upload een bestand of map van de host naar de gastmachine:

`vagrant upload {{pad/naar/bronbestand_of_map}} {{pad/naar/doelbestand_of_map}} {{naam|id}}`

- Comprimeer het bestand of de map voordat het naar de gastmachine wordt geüpload:

`vagrant upload --compress {{pad/naar/bronbestand_of_map}} {{pad/naar/doelbestand_of_map}} {{naam|id}}`

- Geef op welk type compressie wordt gebruikt. Het standaardtype is `zip`:

`vagrant upload --compression-type {{tgz|zip}} {{pad/naar/bronbestand_of_map}} {{pad/naar/doelbestand_of_map}} {{naam|id}}`

- Maak een tijdelijke locatie op de gastmachine aan en upload bestanden naar die locatie:

`vagrant upload --temporary {{pad/naar/bronbestand_of_map}} {{pad/naar/doelbestand_of_map}} {{naam|id}}`
