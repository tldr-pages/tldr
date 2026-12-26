# jj resolve

> Los conflicterende bestanden op met een externe merge-tool.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-resolve>.

- Los alle conflicten op:

`jj resolve`

- Toon alle conflicten:

`jj resolve {{[-l|--list]}}`

- Los conflicten in een opgegeven revisie op:

`jj resolve {{[-r|--revision]}} {{revset}}`

- Los conflicten in opgegeven bestanden op:

`jj resolve {{file1 file2 ...}}`

- Los op door de binnenkomende versies te accepteren:

`jj resolve --tool :theirs`

- Los op door de uitgaande versies te accepteren:

`jj resolve --tool :ours`
