# go mod

> Modulebeheer.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Module_maintenance>.

- Initialiseer een nieuwe module in de huidige map:

`go mod init {{modulenaam}}`

- Download modules naar de lokale cache:

`go mod download`

- Voeg ontbrekende modules toe en verwijder ongebruikte modules:

`go mod tidy`

- Controleer of afhankelijkheden de verwachte inhoud hebben:

`go mod verify`

- Kopieer de broncode van alle afhankelijkheden naar de vendor-map:

`go mod vendor`
