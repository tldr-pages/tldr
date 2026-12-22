# hg commit

> Commit alle gestagede of opgegeven bestanden naar de repository.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/commit>.

- Commit gestagede bestanden naar de repository:

`hg commit`

- Commit een specifiek bestand of een specifieke map:

`hg commit {{pad/naar/bestand_of_map}}`

- Commit met een specifiek bericht:

`hg commit {{[-m|--message]}} {{bericht}}`

- Commit alle bestanden die overeenkomen met een opgegeven patroon:

`hg commit {{[-I|--include]}} {{patroon}}`

- Commit alle bestanden, behalve die welke overeenkomen met een opgegeven patroon:

`hg commit {{[-X|--exclude]}} {{patroon}}`

- Commit in de interactieve modus:

`hg commit {{[-i|--interactive]}}`
