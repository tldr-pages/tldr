# git describe

> Geef een object een voor mensen leesbare naam op basis van een beschikbare ref.
> Meer informatie: <https://git-scm.com/docs/git-describe>.

- Maak een unieke naam voor de huidige commit (de naam bevat de meest recente geannoteerde tag, het aantal extra commits en de afgekorte commit-hash):

`git describe`

- Maak een naam met 4 cijfers voor de afgekorte commit-hash:

`git describe --abbrev=4`

- Genereer een naam met het referentiepad van de tag:

`git describe --all`

- Beschrijf een Git-tag:

`git describe {{v1.0.0}}`

- Maak een naam voor de laatste commit van een opgegeven branch:

`git describe {{branch_naam}}`
