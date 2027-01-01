# git ls-remote

> Git-commando om referenties in een externe repository te tonen op basis van naam of URL.
> Als er geen naam of URL is opgegeven, wordt de geconfigureerde upstream-branch gebruikt, of de remote origin als die niet is geconfigureerd.
> Meer informatie: <https://git-scm.com/docs/git-ls-remote>.

- Toon alle referenties in de standaard externe repository:

`git ls-remote`

- Toon alleen head-referenties in de standaard externe repository:

`git ls-remote --heads`

- Toon alleen tag-referenties in de standaard externe repository:

`git ls-remote {{[-t|--tags]}}`

- Toon alle referenties van een externe repository op basis van naam of URL:

`git ls-remote {{repository_url}}`

- Toon referenties van een externe repository, gefilterd op een patroon:

`git ls-remote {{repository_naam}} "{{patroon}}"`
