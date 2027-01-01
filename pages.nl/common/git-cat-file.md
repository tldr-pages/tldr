# git cat-file

> Toon inhoud of type- en groottegegevens van objecten in een Git-repository.
> Meer informatie: <https://git-scm.com/docs/git-cat-file>.

- Toon de grootte ([s]ize) van de `HEAD`-commit in bytes:

`git cat-file -s HEAD`

- Toon het type ([t]ype: blob, tree, commit, tag) van een opgegeven Git-object:

`git cat-file -t {{8c442dc3}}`

- Toon de inhoud van een opgegeven Git-object op een leesbare manier ([p]retty-print) op basis van het type:

`git cat-file -p {{HEAD~2}}`
