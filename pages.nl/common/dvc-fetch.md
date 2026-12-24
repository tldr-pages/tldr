# dvc fetch

> Download DVC-gevolgde bestanden en mappen van een externe repository.
> Meer informatie: <https://doc.dvc.org/command-reference/fetch>.

- Haal de nieuwste wijzigingen op van de standaard upstream-repository (indien ingesteld):

`dvc fetch`

- Haal wijzigingen op van een specifieke upstream-repository:

`dvc fetch {{[-r|--remote]}} {{remote_naam}}`

- Haal de nieuwste wijzigingen op voor specifieke doelen:

`dvc fetch {{doel1 doel2 ...}}`

- Haal wijzigingen op voor alle branches en tags:

`dvc fetch {{[-a|--all-branches]}} {{[-T|--all-tags]}}`

- Haal wijzigingen op voor alle commits:

`dvc fetch {{[-A|--all-commits]}}`
