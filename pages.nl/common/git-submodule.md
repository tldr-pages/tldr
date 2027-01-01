# git submodule

> Inspecteer, werk bij en beheer submodules.
> Meer informatie: <https://git-scm.com/docs/git-submodule>.

- Bekijk bestaande submodules en de uitgecheckte commit van elk:

`git submodule`

- Installeer de submodules van een repository (opgenomen in `.gitmodules`):

`git submodule update --init --recursive`

- Voeg een Git-repository toe als submodule van de huidige repository:

`git submodule add {{repository_url}}`

- Voeg een Git-repository toe als submodule van de huidige repository, in een specifieke map:

`git submodule add {{repository_url}} {{pad/naar/map}}`

- Werk submodules bij naar hun laatste commits:

`git submodule update --remote`

- Wijzig de URL van een submodule:

`git submodule set-url {{pad/naar/submodule}} {{nieuwe_url}}`

- Schrijf een submodule uit (bijv. voordat je deze met `git rm` uit de repository verwijdert):

`git submodule deinit {{pad/naar/submodule}}`
