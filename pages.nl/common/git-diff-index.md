# git diff-index

> Vergelijk de werkmap met een commit- of tree-object.
> Meer informatie: <https://git-scm.com/docs/git-diff-index>.

- Vergelijk de werkmap met een specifieke commit:

`git diff-index {{commit}}`

- Vergelijk een specifiek bestand of een specifieke map in de werkmap met een commit:

`git diff-index {{commit}} {{pad/naar/bestand_of_map}}`

- Vergelijk de werkmap met de index (staging area) om te controleren op gestagede wijzigingen:

`git diff-index --cached {{commit}}`

- Onderdruk de uitvoer en geef een afsluitstatus terug om op verschillen te controleren:

`git diff-index --quiet {{commit}}`
