# go vet

> Controleer Go-broncode en meld verdachte constructies (bijv. lint je Go-bronbestanden).
> Go vet geeft een exitcode ongelijk aan nul als er problemen zijn gevonden; en nul als er geen problemen zijn gevonden.
> Meer informatie: <https://pkg.go.dev/cmd/vet>.

- Controleer het Go-pakket in de huidige map:

`go vet`

- Controleer het Go-pakket op het opgegeven pad:

`go vet {{pad/naar/bestand_of_map}}`

- Toon beschikbare controles die met go vet kunnen worden uitgevoerd:

`go tool vet help`

- Bekijk details en vlaggen van een bepaalde controle:

`go tool vet help {{controlenaam}}`

- Toon de problematische regels plus `n` regels omringende context:

`go vet -c={{n}}`

- Toon analyse en fouten in JSON-formaat:

`go vet -json`
