# dvc add

> Voeg gewijzigde bestanden toe aan de index.
> Meer informatie: <https://doc.dvc.org/command-reference/add>.

- Voeg één doelbestand toe aan de index:

`dvc add {{pad/naar/bestand}}`

- Voeg een doelmap toe aan de index:

`dvc add {{pad/naar/map}}`

- Voeg recursief alle bestanden in een opgegeven doelmap toe:

`dvc add --recursive {{pad/naar/map}}`

- Voeg een doelbestand toe met een eigen `.dvc`-bestandsnaam:

`dvc add --file {{eigen_naam.dvc}} {{pad/naar/bestand}}`
