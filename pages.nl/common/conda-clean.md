# conda clean

> Verwijder tijdelijke of ongebruikte bestanden: indexcache, lockbestanden, ongebruikte cachepakketten, tarballs en logbestanden.
> Meer informatie: <https://docs.conda.io/projects/conda/en/stable/commands/clean.html>.

- Verwijder alle tijdelijke of ongebruikte bestanden uitgebreid en antwoord ja op alle bevestigingen:

`conda clean {{[-avy|--all --verbose --yes]}}`

- Verwijder alleen indexcache, tarballs en logbestanden:

`conda clean {{[-itl|--index-cache --tarballs --logfiles]}}`

- Verwijder alleen tijdelijke [c]ache-bestanden die eerder niet verwijderd konden worden omdat ze in gebruik waren:

`conda clean {{[-c|--tempfiles]}} {{pad/naar/tijdelijke_bestanden}}`

- Verwijder alleen ongebruikte pakketten. Kan pakketten verwijderen die met softlinks zijn geïnstalleerd:

`conda clean {{[-p|--packages]}}`

- Forceer het verwijderen van alle beschrijfbare pakketten. Breder dan de optie `--all`. Verwijdert pakketten die met softlinks zijn geïnstalleerd:

`conda clean {{[-f|--force-pkgs-dirs]}}`

- Toon de help:

`conda clean {{[-h|--help]}}`
