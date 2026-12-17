# cargo metadata

> Toon de werkruimteleden en opgeloste afhankelijkheden van het huidige pakket als JSON.
> Opmerking: het uitvoerformaat kan in toekomstige versies van Cargo veranderen.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-metadata.html>.

- Toon de werkruimteleden en opgeloste afhankelijkheden van het huidige pakket:

`cargo metadata`

- Toon alleen de werkruimteleden en haal geen afhankelijkheden op:

`cargo metadata --no-deps`

- Toon metadata in een specifiek formaat op basis van de opgegeven versie:

`cargo metadata --format-version {{versie}}`

- Toon metadata waarbij het veld `resolve` alleen afhankelijkheden voor de opgegeven doeltriple bevat (Opmerking: de array `packages` bevat nog steeds de afhankelijkheden voor alle doelen):

`cargo metadata --filter-platform {{doeltriple}}`
