# jj unsign

> Verwijder cryptografische handtekeningen van revisies.
> Zie ook: `jj sign`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-unsign>.

- Verwijder de cryptografische handtekening van de werkkopie-commit:

`jj unsign`

- Verwijder de handtekening van een specifieke revisie:

`jj unsign {{[-r|--revision]}} {{revset}}`

- Verwijder de handtekeningen van meerdere revisies:

`jj unsign {{[-r|--revision]}} {{revset1}} {{[-r|--revision]}} {{revset2}}`
