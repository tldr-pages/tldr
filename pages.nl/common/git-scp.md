# git scp

> Kopieer bestanden uit de huidige werkmap naar de werkmap van een externe repository.
> Onderdeel van `git-extras`. Gebruikt `rsync` voor de overdracht.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-scp>.

- Kopieer niet-gestagede bestanden naar een specifieke remote:

`git scp {{externe_naam}}`

- Kopieer gestagede en niet-gestagede bestanden naar een remote:

`git scp {{externe_naam}} HEAD`

- Kopieer bestanden die in de laatste commit zijn gewijzigd en alle gestagede of niet-gestagede bestanden naar een remote:

`git scp {{externe_naam}} HEAD~1`

- Kopieer specifieke bestanden naar een remote:

`git scp {{externe_naam}} {{pad/naar/bestand1 pad/naar/bestand2 ...}}`

- Kopieer een specifieke map naar een remote:

`git scp {{externe_naam}} {{pad/naar/map}}`
