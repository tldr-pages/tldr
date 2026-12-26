# gnome-screenshot

> Maak een opname van het scherm, een venster of een door de gebruiker gedefinieerd gebied en sla de afbeelding op in een bestand.
> Meer informatie: <https://manned.org/gnome-screenshot>.

- Maak een schermafbeelding en sla deze op op de standaardlocatie, normaal gesproken `~/Pictures`:

`gnome-screenshot`

- Maak een schermafbeelding en sla deze op op de opgegeven bestandslocatie:

`gnome-screenshot {{[-f|--file]}} {{pad/naar/bestand}}`

- Maak een schermafbeelding en sla deze op op het klembord:

`gnome-screenshot {{[-c|--clipboard]}}`

- Maak een schermafbeelding na het opgegeven aantal seconden:

`gnome-screenshot {{[-d|--delay]}} {{5}}`

- Start de grafische interface van GNOME Screenshot:

`gnome-screenshot {{[-i|--interactive]}}`

- Maak een schermafbeelding van het huidige venster en sla deze op op de opgegeven bestandslocatie:

`gnome-screenshot {{[-w|--window]}} {{[-f|--file]}} {{pad/naar/bestand}}`

- Maak een schermafbeelding na het opgegeven aantal seconden en sla deze op op het klembord:

`gnome-screenshot {{[-d|--delay]}} {{10}} {{[-c|--clipboard]}}`

- Toon de versie:

`gnome-screenshot --version`
