# dvc diff

> Toon wijzigingen in DVC-gevolgde bestanden en mappen.
> Meer informatie: <https://doc.dvc.org/command-reference/diff>.

- Vergelijk DVC-gevolgde bestanden van verschillende Git-commits, tags en branches met de huidige werkruimte:

`dvc diff {{commit_hash/tag/branch}}`

- Vergelijk de wijzigingen in DVC-gevolgde bestanden van de ene Git-commit met de andere:

`dvc diff {{revisie1}} {{revisie2}}`

- Vergelijk DVC-gevolgde bestanden, samen met hun nieuwste hash:

`dvc diff --show-hash {{commit}}`

- Vergelijk DVC-gevolgde bestanden en toon de uitvoer als JSON:

`dvc diff --show-json --show-hash {{commit}}`

- Vergelijk DVC-gevolgde bestanden en toon de uitvoer als Markdown:

`dvc diff --show-md --show-hash {{commit}}`
