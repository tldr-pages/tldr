# jj operation show

> Toon repositorywijzigingen in een operatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-show>.

- Toon de repositorywijzigingen in de huidige operatie ten opzichte van de bovenliggende operatie:

`jj {{[op|operation]}} show`

- Toon de repositorywijzigingen in een specifieke operatie:

`jj {{[op|operation]}} show {{operatie_id}}`

- Toon de repositorywijzigingen met patchdetails:

`jj {{[op|operation]}} show {{[-p|--patch]}} {{operatie_id}}`

- Toon een samenvatting van de gewijzigde paden in een operatie:

`jj {{[op|operation]}} show {{[-s|--summary]}} {{operatie_id}}`

- Toon een histogram van de wijzigingen in een operatie:

`jj {{[op|operation]}} show --stat {{operatie_id}}`

- Toon wijzigingen zonder graaf:

`jj {{[op|operation]}} show {{[-G|--no-graph]}} {{operatie_id}}`
