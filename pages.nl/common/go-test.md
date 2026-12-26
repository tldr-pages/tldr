# go test

> Test Go-pakketten (bestanden moeten eindigen op `_test.go`).
> Opmerking: `./...` is een Go-pakketpatroon dat door Go-tooling wordt begrepen. Het komt overeen met het huidige pakket en alle pakketten recursief onder de huidige map.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Testing_flags>.

- Test het pakket in de huidige map:

`go test`

- Test het pakket in de huidige map [v]erbose:

`go test -v`

- Test de pakketten in de huidige map en alle submappen:

`go test -v ./...`

- Test het pakket in de huidige map en voer alle benchmarks uit:

`go test -v -bench .`

- Test het pakket in de huidige map en voer alle benchmarks 50 seconden uit:

`go test -v -bench . -benchtime 50s`

- Test het pakket met dekkingsanalyse:

`go test -cover`
