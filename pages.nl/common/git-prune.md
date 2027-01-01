# git prune

> Git-commando om alle onbereikbare objecten uit de objectdatabase te prunen.
> Dit commando wordt vaak niet direct gebruikt, maar als intern commando van `git gc`.
> Meer informatie: <https://git-scm.com/docs/git-prune>.

- Simuleer het pruning en toon wat er verwijderd zou worden:

`git prune {{[-n|--dry-run]}}`

- Prune onbereikbare objecten en toon op `stdout` wat is geprund:

`git prune {{[-v|--verbose]}}`

- Prune onbereikbare objecten en toon de voortgang:

`git prune --progress`
