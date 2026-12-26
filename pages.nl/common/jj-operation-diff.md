# jj operation diff

> Vergelijk de wijzigingen in de repository tussen twee operaties.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-diff>.

- Vergelijk de repositorywijzigingen in een specifieke operatie met de bovenliggende operatie:

`jj {{[op|operation]}} diff {{[--op|--operation]}} {{operatie_id}}`

- Vergelijk de repositorywijzigingen tussen twee specifieke operaties:

`jj {{[op|operation]}} diff {{[-f|--from]}} {{van_op}} {{[-t|--to]}} {{naar_op}}`

- Toon een diff met een patch van de wijzigingen aan wijzigingen:

`jj {{[op|operation]}} diff {{[-p|--patch]}} {{[--op|--operation]}} {{operatie_id}}`

- Toon de diff als histogram van wijzigingen:

`jj {{[op|operation]}} diff --stat {{[--op|--operation]}} {{operatie_id}}`

- Toon de diff zonder graaf:

`jj {{[op|operation]}} diff {{[-G|--no-graph]}} {{[--op|--operation]}} {{operatie_id}}`
