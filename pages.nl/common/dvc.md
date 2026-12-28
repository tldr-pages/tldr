# dvc

> Dataversiebeheersysteem voor machine learning-projecten.
> Sommige subcommando's, zoals `commit`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://doc.dvc.org/command-reference>.

- Initialiseer een nieuw DVC-project:

`dvc init`

- Configureer een externe opslaglocatie:

`dvc remote add {{opslag_naam}} {{url}}`

- Voeg een of meer gegevensbestanden of -mappen toe aan het volgen:

`dvc add {{pad/naar/bestand_of_map}}`

- Toon de projectstatus:

`dvc status`

- Upload gevolgde bestanden naar externe opslag:

`dvc push`

- Download gevolgde bestanden van externe opslag:

`dvc pull`

- Toon de help:

`dvc {{[-h|--help]}}`

- Toon de versie:

`dvc --version`
