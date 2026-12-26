# jj rebase

> Verplaats revisies naar andere bovenliggende revisie(s).
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-rebase>.

- Verplaats de opgegeven revisies naar andere bovenliggende revisie(s):

`jj rebase {{[-r|--revisions]}} {{revset}} {{[-o|--onto]}} {{revset}}`

- Verplaats de opgegeven revisies en al hun nakomelingen:

`jj rebase {{[-s|--source]}} {{revset}} {{[-o|--onto]}} {{revset}}`

- Verplaats alle revisies in de branch die de opgegeven revisies bevat:

`jj rebase {{[-b|--branch]}} {{revset}} {{[-o|--onto]}} {{revset}}`

- Verplaats revisies naar vóór en/of na andere revisies:

`jj rebase {{[-r|--revisions]}} {{revset}} {{[-B|--insert-before]}} {{revset}} {{[-A|--insert-after]}} {{revset}}`
