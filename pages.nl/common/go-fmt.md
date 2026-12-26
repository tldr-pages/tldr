# go fmt

> Formatteer Go-bronbestanden en toon de namen van de gewijzigde bestanden.
> Opmerking: `./...` is een Go-pakketpatroon dat door Go-tooling wordt begrepen. Het komt overeen met het huidige pakket en alle pakketten recursief onder de huidige map.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Gofmt__reformat__package_sources>.

- Formatteer Go-bronbestanden in de huidige map:

`go fmt`

- Formatteer een specifiek Go-pakket in je importpad (`$GOPATH/src`):

`go fmt {{pad/naar/pakket}}`

- Formatteer het pakket in de huidige map en alle submappen (let op de `...`):

`go fmt {{./...}}`

- Toon welke formatteercommando's zouden zijn uitgevoerd, zonder iets te wijzigen:

`go fmt -n`

- Toon welke formatteercommando's worden uitgevoerd terwijl ze draaien:

`go fmt -x`
