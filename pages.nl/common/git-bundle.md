# git bundle

> Verpak objecten en referenties in een archief.
> Meer informatie: <https://git-scm.com/docs/git-bundle>.

- Maak een bundelbestand met alle objecten en referenties van een specifieke branch:

`git bundle create {{pad/naar/bestand.bundle}} {{branch_naam}}`

- Maak een bundelbestand van alle branches:

`git bundle create {{pad/naar/bestand.bundle}} --all`

- Maak een bundelbestand van de laatste 5 commits van de huidige branch:

`git bundle create {{pad/naar/bestand.bundle}} -5 {{HEAD}}`

- Maak een bundelbestand van de laatste 7 dagen:

`git bundle create {{pad/naar/bestand.bundle}} --since 7.days {{HEAD}}`

- Controleer of een bundelbestand geldig is en op de huidige repository kan worden toegepast:

`git bundle verify {{pad/naar/bestand.bundle}}`

- Toon op `stdout` de lijst met referenties in een bundel:

`git bundle unbundle {{pad/naar/bestand.bundle}}`

- Pak een specifieke branch uit een bundelbestand uit in de huidige repository:

`git pull {{pad/naar/bestand.bundle}} {{branch_naam}}`

- Maak een nieuwe repository aan vanuit een bundel:

`git clone {{pad/naar/bestand.bundle}}`
