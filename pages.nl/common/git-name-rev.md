# git name-rev

> Beschrijf een commit met behulp van bestaande refnamen.
> Meer informatie: <https://git-scm.com/docs/git-name-rev>.

- Toon de naam voor `HEAD`:

`git name-rev HEAD`

- Toon alleen de naam:

`git name-rev --name-only HEAD`

- Som alle overeenkomende refnamen op:

`git name-rev --all`

- Gebruik alleen tags om de commit te benoemen:

`git name-rev --tags HEAD`

- Sluit af met een status ongelijk aan nul in plaats van `undefined` te tonen voor onbekende commits:

`git name-rev --no-undefined {{commit-ish}}`

- Toon namen voor meerdere commits:

`git name-rev HEAD~1 HEAD~2 main`

- Beperk namen tot branch-refs:

`git name-rev --refs refs/heads/ {{commit-ish}}`

- Lees commit-ID's van `stdin`:

`echo "{{commit-ish}}" | git name-rev --annotate-stdin`
