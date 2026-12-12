# go list

> Toon pakketten of modules.
> Opmerking: `./...` is een Go-pakketpatroon dat door Go-tooling wordt begrepen. Het komt overeen met het huidige pakket en alle pakketten recursief onder de huidige map.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-List_packages_or_modules>.

- Toon pakketten:

`go list ./...`

- Toon standaardpakketten:

`go list std`

- Toon pakketten in JSON-formaat:

`go list -json time net/http`

- Toon module-afhankelijkheden en beschikbare updates:

`go list -m -u all`
