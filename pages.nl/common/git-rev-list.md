# git rev-list

> Toon revisies (commits) in omgekeerd chronologische volgorde.
> Meer informatie: <https://git-scm.com/docs/git-rev-list>.

- Toon alle commits in de huidige branch:

`git rev-list HEAD`

- Toon de laatste commit die een specifiek bestand heeft gewijzigd (toegevoegd/bewerkt/verwijderd) in de huidige branch:

`git rev-list {{[-n|--max-count]}} 1 HEAD -- {{pad/naar/bestand}}`

- Toon commits die recenter zijn dan een specifieke datum, in een specifieke branch:

`git rev-list --since "{{2019-12-01 00:00:00}}" {{branch_naam}}`

- Toon alle mergecommits in een specifieke commit:

`git rev-list --merges {{commit}}`

- Toon het aantal commits sinds een specifieke tag:

`git rev-list {{tag_naam}}..HEAD --count`
