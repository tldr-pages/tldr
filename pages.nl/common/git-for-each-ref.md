# git for-each-ref

> Toon en formatteer optioneel referenties (branches, tags) in een Git-repository.
> Meer informatie: <https://git-scm.com/docs/git-for-each-ref>.

- Toon alle refs (branches en tags):

`git for-each-ref`

- Toon alleen branches:

`git for-each-ref refs/heads/`

- Toon alleen tags:

`git for-each-ref refs/tags/`

- Toon branches die in `HEAD` zijn samengevoegd:

`git for-each-ref --merged HEAD refs/heads/`

- Toon de korte namen van alle refs:

`git for-each-ref --format "%(refname:short)"`

- Sorteer refs op committerdatum (meest recent eerst):

`git for-each-ref --sort -committerdate`

- Sorteer refs op committerdatum (oudste eerst):

`git for-each-ref --sort committerdate`

- Beperk de uitvoer tot een opgegeven aantal refs:

`git for-each-ref --count {{aantal}}`
