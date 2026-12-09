# docker buildx du

> Bekijk het schijfgebruik van een builder.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/du/>.

- Toon het schijfgebruik:

`docker buildx du`

- Filter de uitvoer op basis van een specifieke voorwaarde:

`docker buildx du --filter "{{description~=golang}}"`

- Toon uitgebreide uitvoer:

`docker buildx du --verbose`

- Formatteer de uitvoer met een Go-template:

`docker buildx du --format "table \{\{.ID\}\}    \{\{.Description\}\}"`

- Toon de uitvoer als opgemaakte JSON met het `jq`-commando:

`docker buildx du --format json | jq .`

- Bekijk het schijfgebruik van een specifieke builder:

`docker buildx du --builder {{buildernaam}}`
