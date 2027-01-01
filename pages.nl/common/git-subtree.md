# git subtree

> Voeg subtrees samen of splits een repository op in subtrees.
> Meer informatie: <https://manned.org/git-subtree>.

- Voeg een Git-repository toe als subtree en squash de commits samen:

`git subtree add {{[-P|--prefix]}} {{pad/naar/map}} --squash {{repository_url}} {{branch_naam}}`

- Werk de subtree-repository bij naar de laatste commit:

`git subtree pull {{[-P|--prefix]}} {{pad/naar/map}} {{repository_url}} {{branch_naam}}`

- Voeg recente wijzigingen tot en met de laatste subtree-commit samen in de subtree:

`git subtree merge {{[-P|--prefix]}} {{pad/naar/map}} --squash {{repository_url}} {{branch_naam}}`

- Push commits naar een subtree-repository:

`git subtree push {{[-P|--prefix]}} {{pad/naar/map}} {{repository_url}} {{branch_naam}}`

- Haal een nieuwe projectgeschiedenis uit de geschiedenis van een subtree:

`git subtree split {{[-P|--prefix]}} {{pad/naar/map}} {{repository_url}} {{[-b|--branch]}} {{branch_naam}}`
