# jj operation abandon

> Gooi de operatiegeschiedenis van een `jj`-repository weg.
> Zie ook: `jj operation log`, `jj operation restore`, `jj operation revert`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-abandon>.

- Gooi een specifieke operatie weg:

`jj {{[op|operation]}} abandon {{operatie_id}}`

- Gooi een specifieke operatie en al zijn voorouders weg:

`jj {{[op|operation]}} abandon ..{{operatie_id}}`

- Gooi recente operaties weg na het herstellen van een eerdere toestand:

`jj {{[op|operation]}} abandon {{operatie_id}}..@-`
