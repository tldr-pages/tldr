# jj operation

> Werk met het operatielog van een `jj`-repository.
> Sommige subcommando's, zoals `abandon`, `diff`, `integrate`, `log`, `restore`, `revert` en `show`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation>.

- Toon het operatielog:

`jj {{[op|operation]}} log`

- Gooi een specifieke operatie weg:

`jj {{[op|operation]}} abandon {{operatie}}`

- Herstel de repository naar de toestand op een opgegeven operatie:

`jj {{[op|operation]}} restore {{operatie}}`

- Maak een eerdere operatie ongedaan door het omgekeerde ervan toe te passen:

`jj {{[op|operation]}} revert {{operatie}}`

- Toon de wijzigingen aan de repository in een operatie:

`jj {{[op|operation]}} show {{operatie}}`

- Toon statistieken, samenvatting en patch van de wijzigingen in een operatie:

`jj {{[op|operation]}} show {{--stat}} {{[-s|--summary]}} {{[-p|--patch]}} {{operatie}}`

- Vergelijk de repositorywijzigingen tussen twee operaties:

`jj {{[op|operation]}} diff {{[-f|--from]}} {{van_op}} {{[-t|--to]}} {{naar_op}}`

- Toon de diff als histogram van wijzigingen:

`jj {{[op|operation]}} diff {{--stat}} {{[--op|--operation]}} {{operatie_id}}`
