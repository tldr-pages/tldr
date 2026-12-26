# go build

> Compileer Go-broncode.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Compile_packages_and_dependencies>.

- Compileer een 'package main'-bestand (de uitvoer is de bestandsnaam zonder extensie):

`go build {{pad/naar/main.go}}`

- Compileer en geef de naam van het uitvoerbestand op:

`go build -o {{pad/naar/binary}} {{pad/naar/bron.go}}`

- Compileer een pakket:

`go build -o {{pad/naar/binary}} {{pad/naar/pakket}}`

- Compileer een hoofdpakket tot een uitvoerbaar bestand, met detectie van datarace's ingeschakeld:

`go build -race -o {{pad/naar/uitvoerbaar_bestand}} {{pad/naar/hoofdpakket}}`
