# go install

> Compileer en installeer pakketten die door de importpaden worden genoemd.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Compile_and_install_packages_and_dependencies>.

- Compileer en installeer het huidige pakket:

`go install`

- Compileer en installeer een specifiek lokaal pakket:

`go install {{pad/naar/pakket}}`

- Installeer de nieuwste versie van een programma en negeer `go.mod` in de huidige map:

`go install {{golang.org/x/tools/gopls}}@{{latest}}`

- Installeer een programma in de versie die door `go.mod` in de huidige map is geselecteerd:

`go install {{golang.org/x/tools/gopls}}`
