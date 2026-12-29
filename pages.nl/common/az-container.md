# az container

> Beheer Azure Container Instances.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/container>.

- Maak een container aan in een containergroep:

`az container create {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}} --image {{image_naam}} {{[-os|--os-type]}} {{windows|linux}} --cpu {{aantal_cpu_cores}} --memory {{geheugen_in_GB}}`

- Voer een commando uit in een draaiende container van een containergroep:

`az container exec {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{containergroep_naam}} --exec-command "{{commando}}"`

- Bekijk de logs van een container in een containergroep:

`az container logs {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Toon de details van een containergroep:

`az container show {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Start alle containers in een containergroep:

`az container start {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Stop alle containers in een containergroep:

`az container stop {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Verwijder een containergroep:

`az container delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`
