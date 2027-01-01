# git show

> Toon verschillende soorten Git-objecten (commits, tags, enz.).
> Meer informatie: <https://git-scm.com/docs/git-show>.

- Toon informatie over de laatste commit (hash, bericht, wijzigingen en andere metadata):

`git show`

- Toon informatie over een specifieke commit, tag of branch (zoals `HEAD` voor de laatste commit):

`git show {{commit|tag|branch}}`

- Toon een samenvatting van de wijzigingen in een specifieke commit:

`git show --summary {{commit}}`

- Negeer witruimte bij het vergelijken van regels:

`git show {{[-w|--ignore-all-space]}}`

- Toon het bericht van een commit op één regel en onderdruk de diff-uitvoer:

`git show --oneline {{[-s|--no-patch]}} {{commit}}`

- Toon diff-statistieken voor gewijzigde bestanden (zoals toegevoegde en verwijderde regels):

`git show --stat {{commit}}`

- Toon een vereenvoudigde lijst van alle in een commit gewijzigde bestanden (gewijzigd, toegevoegd en verwijderd):

`git show --name-only {{commit}}`

- Toon de inhoud van een bestand zoals het was bij een opgegeven revisie (bijv. branch, tag of commit):

`git show {{revisie}}:{{pad/naar/bestand}}`
