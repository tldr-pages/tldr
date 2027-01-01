# git show-branch

> Toon branches en hun commits.
> Meer informatie: <https://git-scm.com/docs/git-show-branch>.

- Toon een samenvatting van de laatste commit van een branch:

`git show-branch {{branch_naam|ref|commit}}`

- Vergelijk commits in de geschiedenis van meerdere commits of branches:

`git show-branch {{branch_naam1|ref1|commit1 branch_naam2|ref2|commit2 ...}}`

- Vergelijk alle remote-tracking branches:

`git show-branch {{[-r|--remotes]}}`

- Vergelijk zowel lokale als remote-tracking branches:

`git show-branch {{[-a|--all]}}`

- Toon de laatste commits in alle branches:

`git show-branch {{[-a|--all]}} --list`

- Vergelijk een opgegeven branch met de huidige branch:

`git show-branch --current {{commit|branch_naam|ref}}`

- Toon de commitnaam in plaats van de relatieve naam:

`git show-branch --sha1-name --current {{current|branch_naam|ref}}`

- Ga een opgegeven aantal commits voorbij de gemeenschappelijke voorouder door:

`git show-branch --more={{5}} {{branch_naam1|ref1|commit1 branch_naam2|ref2|commit2 ...}}`
