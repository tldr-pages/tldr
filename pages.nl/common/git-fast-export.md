# git fast-export

> Exporteer de inhoud en geschiedenis van een Git-repository in een streambaar tekstformaat.
> Meer informatie: <https://manned.org/git-fast-export>.

- Exporteer de volledige geschiedenis van de Git-repository naar `stdout`:

`git fast-export --all`

- Exporteer de volledige repository naar een bestand:

`git fast-export --all >{{pad/naar/bestand}}`

- Exporteer alleen een specifieke branch:

`git fast-export {{main}}`

- Exporteer met `progress`-statements na elke `n` objecten (om de voortgang tijdens `git fast-import` te tonen):

`git fast-export --progress {{n}} --all >{{pad/naar/bestand}}`

- Exporteer alleen de geschiedenis van een specifieke submap:

`git fast-export --all -- {{pad/naar/map}} >{{pad/naar/bestand}}`
