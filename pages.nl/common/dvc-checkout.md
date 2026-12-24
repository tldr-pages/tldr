# dvc checkout

> Check gegevensbestanden en -mappen uit de cache uit.
> Meer informatie: <https://doc.dvc.org/command-reference/checkout>.

- Check de nieuwste versie van alle doelbestanden en -mappen uit:

`dvc checkout`

- Check de nieuwste versie van een opgegeven doel uit:

`dvc checkout {{doel}}`

- Check een specifieke versie van een doel uit vanuit een andere Git-commit/tag/branch:

`git checkout {{commit_hash|tag|branch}} {{doel}} && dvc checkout {{doel}}`
