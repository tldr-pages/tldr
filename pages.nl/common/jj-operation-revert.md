# jj operation revert

> Maak een eerdere operatie ongedaan door het omgekeerde ervan toe te passen in een `jj`-repository.
> Zie ook: `jj operation log`, `jj operation restore`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-revert>.

- Maak de meest recente operatie ongedaan:

`jj {{[op|operation]}} revert`

- Maak een specifieke operatie ongedaan:

`jj {{[op|operation]}} revert {{operatie_id}}`

- Maak alleen de repositorytoestand en lokale bookmarks van een operatie ongedaan:

`jj {{[op|operation]}} revert --what repo {{operatie_id}}`
