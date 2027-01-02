# jj operation restore

> Herstel de repository naar een eerdere toestand in het operatielog.
> Zie ook: `jj undo`, `jj operation log`, `jj operation revert`, `jj operation show`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-restore>.

- Herstel de repositorytoestand op een specifieke operatie:

`jj {{[op|operation]}} restore {{operatie_id}}`

- Herstel alleen de repositorytoestand en lokale bookmarks (negeer remote-tracking bookmarks):

`jj {{[op|operation]}} restore --what repo {{operatie_id}}`
