# git merge-base

> Zoek een gemeenschappelijke voorouder van twee commits.
> Meer informatie: <https://git-scm.com/docs/git-merge-base>.

- Toon de beste gemeenschappelijke voorouder van twee commits:

`git merge-base {{commit_1}} {{commit_2}}`

- Toon alle beste gemeenschappelijke voorouders van twee commits:

`git merge-base {{[-a|--all]}} {{commit_1}} {{commit_2}}`

- Controleer of een commit een voorouder is van een specifieke commit:

`git merge-base --is-ancestor {{voorouder_commit}} {{commit}}`
