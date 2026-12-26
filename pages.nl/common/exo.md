# exo

> Beheer de Exoscale-services.
> Sommige subopdrachten zoals `compute` hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://community.exoscale.com/reference/cli/exo/storage/list/index.md>.

- Configureer de exo-opdrachtregel:

`exo config`

- Genereer het exo-autocompletionscript voor een opgegeven shell:

`exo completion {{zsh}}`

- Toon alle beschikbare zones en geef ze weer als JSON:

`exo zone {{[-O|--output-format]}} {{json}}`

- Maak stilletjes een Compute-instance aan in een specifieke zone (schakelt de niet-essentiële uitvoer van de opdracht uit):

`exo compute instance create {{instance_naam}} --zone {{zone}} {{[-Q|--quiet]}}`

- Toon alleen de naam van alle buckets in de organisatie:

`exo storage list --output-template '\{\{ .Name \}\}'`

- Toon de help voor een specifieke subopdracht:

`exo {{iam}} {{[-h|--help]}}`
