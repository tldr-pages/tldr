# git worktree

> Beheer meerdere werkbomen die aan dezelfde repository gekoppeld zijn.
> Meer informatie: <https://git-scm.com/docs/git-worktree>.

- Voeg een nieuwe worktree-map toe voor een branch met dezelfde naam (wordt aangemaakt als die ontbreekt):

`git worktree add {{branch}}`

- Maak een nieuwe map aan waarin de opgegeven branch is uitgecheckt:

`git worktree add {{pad/naar/map}} {{branch}}`

- Maak een nieuwe map aan waarin een nieuwe branch is uitgecheckt:

`git worktree add {{pad/naar/map}} -b {{nieuwe_branch}}`

- Toon alle werkmappen (inclusief de primaire):

`git worktree list`

- Verplaats een bestaande worktree naar een nieuwe locatie:

`git worktree move {{pad/naar/worktree}} {{pad/naar/nieuwe_worktree}}`

- Verwijder een worktree-map en de bijbehorende metadata (alleen als er geen niet-gecommitte wijzigingen zijn):

`git worktree remove {{pad/naar/worktree}}`

- Verwijder de metadata van een worktree-map die handmatig is verwijderd:

`git worktree prune`
