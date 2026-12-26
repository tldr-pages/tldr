# jj arrange

> Rangschik de commitgraaf interactief.
> Zie ook: `jj rebase`, `jj squash`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-arrange>.

- Rangschik interactief de commits die zijn ingesteld via `revsets.arrange` (standaard de aanpasbare commits):

`jj arrange`

- Rangschik interactief specifieke revisies:

`jj arrange {{[-r|--revisions]}} {{revset}}`

- Rangschik interactief meerdere revsets:

`jj arrange {{[-r|--revisions]}} {{revset1}} {{[-r|--revisions]}} {{revset2}}`

- Rangschik interactief een stapel commits van `trunk` tot de huidige revisie:

`jj arrange {{[-r|--revisions]}} 'trunk()..@'`
