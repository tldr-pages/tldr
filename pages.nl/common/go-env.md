# go env

> Beheer omgevingsvariabelen die door de Go-toolchain worden gebruikt.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Print_Go_environment_information>.

- Toon alle omgevingsvariabelen:

`go env`

- Toon een specifieke omgevingsvariabele:

`go env {{GOPATH}}`

- Stel een omgevingsvariabele in op een waarde:

`go env -w {{GOBIN}}={{pad/naar/map}}`

- Zet de waarde van een omgevingsvariabele terug:

`go env -u {{GOBIN}}`
