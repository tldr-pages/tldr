# go get

> Voeg een afhankelijkheidspakket toe, of download pakketten in de verouderde GOPATH-modus.
> Opmerking: `./...` is een Go-pakketpatroon dat door Go-tooling wordt begrepen. Het komt overeen met het huidige pakket en alle pakketten recursief onder de huidige map.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Add_dependencies_to_current_module_and_install_them>.

- Voeg een opgegeven pakket toe aan `go.mod` in moduulmodus, of installeer het pakket in GOPATH-modus:

`go get {{example.com/pkg}}`

- Wijzig het pakket naar een opgegeven versie in modulebewuste modus:

`go get {{example.com/pkg}}@{{v1.2.3}}`

- Verwijder een opgegeven pakket:

`go get {{example.com/pkg}}@{{none}}`

- Werk een pakket bij naar de nieuwste release:

`go get -u example.com/pkg`

- Werk directe afhankelijkheden bij:

`go get -u`

- Werk directe en indirecte afhankelijkheden bij:

`go get -u ./...`

- Werk directe, indirecte en testafhankelijkheden bij:

`go get -u -t ./...`
