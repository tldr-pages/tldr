# jj new

> Maak een nieuwe lege wijziging aan.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-new>.

- Maak een nieuwe lege wijziging aan bovenop de huidige revisie:

`jj new`

- Maak een nieuwe lege wijziging aan bovenop een specifieke revisie:

`jj new {{revisie}}`

- Maak een nieuwe merge-wijziging aan bovenop meerdere revisies:

`jj new {{revset1 revset2 ...}}`

- Voeg een nieuwe lege wijziging in tussen opgegeven revisies:

`jj new {{[-A|--insert-after]}} {{revsets}} {{[-B|--insert-before]}} {{revsets}}`
