# cargo deb

> Maak Debian-pakketten van Cargo-projecten.
> Opmerking: dit is geen ingebouwd Cargo-commando, je moet het eerst installeren.
> Meer informatie: <https://github.com/kornelski/cargo-deb>.

- Maak een Debian-pakket van een project:

`cargo deb`

- Schrijf het `.deb`-bestand naar het opgegeven bestand of de opgegeven map:

`cargo deb {{[-o|--output]}} {{pad/naar/bestand_of_map}}`

- Compileer voor de opgegeven Rust-doeltriple:

`cargo deb --target {{x86_64-unknown-linux-gnu}}`

- Kies welk pakket in een Cargo-werkruimte wordt gebruikt:

`cargo deb {{[-p|--package]}} {{pakketnaam}}`

- Installeer het aangemaakte pakket direct:

`cargo deb --install`
