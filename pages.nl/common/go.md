# go

> Beheer Go-broncode.
> Sommige subcommando's zoals `build` hebben hun eigen documentatie.
> Meer informatie: <https://pkg.go.dev/cmd/go>.

- Download en installeer een pakket, opgegeven met zijn importpad:

`go get {{pad/naar/pakket}}`

- Compileer en voer een bronbestand uit (het moet een `main`-pakket bevatten):

`go run {{bestand}}.go`

- Compileer een bronbestand tot een uitvoerbaar bestand met een opgegeven naam:

`go build -o {{uitvoerbaar_bestand}} {{bestand}}.go`

- Compileer het pakket in de huidige map:

`go build`

- Voer alle testgevallen van het huidige pakket uit (bestanden moeten eindigen op `_test.go`):

`go test`

- Compileer en installeer het huidige pakket:

`go install`

- Initialiseer een nieuwe module in de huidige map:

`go mod init {{modulenaam}}`
