# git bug

> Een gedistribueerde bugtracker die de interne opslag van Git gebruikt, zodat er geen bestanden aan je project worden toegevoegd.
> Je kunt je problemen indienen bij dezelfde Git-remote die je gebruikt om met anderen samen te werken, net als bij commits en branches.
> Meer informatie: <https://github.com/git-bug/git-bug/blob/master/doc/md/git-bug.md>.

- Maak een nieuwe identiteit aan:

`git bug user create`

- Maak een nieuwe bug aan:

`git bug add`

- Push een nieuwe bugvermelding naar een remote:

`git bug push`

- Haal updates op:

`git bug pull`

- Toon bestaande bugs:

`git bug ls`

- Filter en sorteer bugs met een query:

`git bug ls "{{status}}:{{open}} {{sort}}:{{edit}}"`

- Zoek naar bugs op tekstinhoud:

`git bug ls "{{zoekopdracht}}" baz`
