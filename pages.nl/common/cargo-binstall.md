# cargo binstall

> Installeer Rust-binaries uit CI-artefacten.
> Valt terug op `cargo install` (vanuit broncode) als er geen binaries beschikbaar zijn.
> Opmerking: dit is geen ingebouwd Cargo-commando, je moet het eerst installeren.
> Meer informatie: <https://github.com/cargo-bins/cargo-binstall>.

- Installeer een pakket vanaf <https://crates.io>:

`cargo binstall {{pakket}}`

- Installeer een specifieke versie van een pakket (standaard de nieuwste):

`cargo binstall {{pakket}}@{{versie}}`

- Installeer een pakket en schakel bevestigingsvragen uit:

`cargo binstall {{[-y|--no-confirm]}} {{pakket}}`
