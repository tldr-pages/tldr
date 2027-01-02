# git update-ref

> Git-commando om Git-refs aan te maken, bij te werken en te verwijderen.
> Meer informatie: <https://git-scm.com/docs/git-update-ref>.

- Verwijder een ref, handig om de eerste commit zacht te resetten:

`git update-ref -d {{HEAD}}`

- Werk een ref bij met een bericht:

`git update-ref -m {{bericht}} {{HEAD}} {{4e95e05}}`
