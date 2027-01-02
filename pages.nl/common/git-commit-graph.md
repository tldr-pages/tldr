# git commit-graph

> Schrijf en verifieer Git commit-graph-bestanden.
> Meer informatie: <https://git-scm.com/docs/git-commit-graph>.

- Schrijf een commit-graph-bestand voor de verpakte commits in de lokale map `.git` van de repository:

`git commit-graph write`

- Schrijf een commit-graph-bestand met alle bereikbare commits:

`git show-ref {{[-s|--hash]}} | git commit-graph write --stdin-commits`

- Schrijf een commit-graph-bestand met alle commits in het huidige commit-graph-bestand samen met die welke vanaf `HEAD` bereikbaar zijn:

`git rev-parse {{HEAD}} | git commit-graph write --stdin-commits --append`
