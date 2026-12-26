# conda package

> Maak laag-niveau-conda-pakketten aan.
> Meer informatie: <https://docs.conda.io/projects/conda/en/stable/commands/package.html>.

- Toon het conda-pakket uit een bestand:

`conda package {{[-w|--which]}} {{pad/naar/bestand}}`

- Verwijder alle niet-gevolgde bestanden:

`conda package {{[-r|--reset]}}`

- Toon alle niet-gevolgde bestanden:

`conda package {{[-u|--untracked]}}`

- Geef de pakketnaam van het aan te maken pakket op:

`conda package --pkg-name {{naam}}`

- Geef de pakketversie van het aan te maken pakket op:

`conda package --pkg-version {{versie}}`

- Geef het buildnummer van het aan te maken pakket op:

`conda package --pkg-build {{buildnummer}}`
