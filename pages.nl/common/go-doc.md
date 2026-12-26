# go doc

> Bekijk de documentatie van een pakket of symbool.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Show_documentation_for_package_or_symbol>.

- Bekijk de documentatie van het huidige pakket:

`go doc`

- Toon de pakketdocumentatie en geëxporteerde symbolen:

`go doc {{encoding/json}}`

- Toon ook de documentatie van symbolen:

`go doc -all {{encoding/json}}`

- Toon ook de broncode:

`go doc -all -src {{encoding/json}}`

- Toon een specifiek symbool:

`go doc -all -src {{encoding/json.Number}}`
