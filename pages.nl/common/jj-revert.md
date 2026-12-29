# jj revert

> Pas het omgekeerde van de opgegeven revisie(s) toe.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-revert>.

- Pas het omgekeerde toe van de revisies die door de opgegeven revsets zijn aangegeven (bijv. `B::D`, `A..D`, `B|C|D`, enz.):

`jj revert {{[-r|--revisions]}} {{revsets}}`

- Pas het omgekeerde toe bovenop de opgegeven revisies:

`jj revert {{[-r|--revisions]}} {{revsets}} {{[-d|--destination]}} {{revsets}}`

- Pas het omgekeerde toe vóór en/of na de opgegeven revisies:

`jj revert {{[-r|--revisions]}} {{revsets}} {{[-B|--insert-before]}} {{revsets}} {{[-A|--insert-after]}} {{revsets}}`
