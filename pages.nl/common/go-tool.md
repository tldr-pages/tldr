# go tool

> Voer een Go-tool of -commando uit.
> Voer een Go-commando uit als zelfstandige binary, meestal om te debuggen.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Run_specified_go_tool>.

- Toon beschikbare tools:

`go tool`

- Voer de go-linktool uit:

`go tool link {{pad/naar/main.o}}`

- Toon het commando dat zou worden uitgevoerd, maar voer het niet uit (vergelijkbaar met `whereis`):

`go tool -n {{commando}} {{argumenten}}`

- Bekijk de documentatie van een opgegeven tool:

`go tool {{commando}} --help`

- Toon alle beschikbare doelen voor cross-compilatie:

`go tool dist list`
