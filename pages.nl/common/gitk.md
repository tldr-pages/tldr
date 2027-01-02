# gitk

> Bekijk Git-repositories grafisch.
> Zie ook: `git gui`, `git cola`, `tig`.
> Meer informatie: <https://git-scm.com/docs/gitk>.

- Toon de repositorybrowser voor de huidige Git-repository:

`gitk`

- Toon de repositorybrowser voor een specifiek bestand of een specifieke map:

`gitk {{pad/naar/bestand_of_map}}`

- Toon commits van 1 week geleden tot nu:

`gitk --since="1 week ago"`

- Toon commits ouder dan 1/1/2015:

`gitk --until="1/1/2015"`

- Toon maximaal 100 wijzigingen in alle branches:

`gitk --max-count=100 --all`
