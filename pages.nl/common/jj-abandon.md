# jj abandon

> Laat een revisie vallen en rebase de nakomelingen op de bovenliggende revisie(s).
> Als je een revisie laat vallen, wordt de bijbehorende change-ID verwijderd.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-abandon>.

- Laat revisies vallen die door de opgegeven revsets zijn aangegeven (bijv. `B::D`, `A..D`, `B|C|D`, enz.):

`jj abandon {{revsets}}`

- Laat revisies vallen zonder hun bookmarks te verwijderen; ze worden in plaats daarvan naar de bovenliggende revisies verplaatst:

`jj abandon --retain-bookmarks {{revsets}}`

- Laat revisies vallen zonder de inhoud van hun onderliggende revisies te wijzigen:

`jj abandon --restore-descendants {{revsets}}`
