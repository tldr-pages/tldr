# cargo package

> Stel een lokaal pakket samen tot een distribueerbare tarball (een `.crate`-bestand).
> Vergelijkbaar met `cargo publish --dry-run`, maar met meer opties.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-package.html>.

- Voer controles uit en maak een `.crate`-bestand aan (equivalent van `cargo publish --dry-run`):

`cargo package`

- Toon welke bestanden in de tarball zouden worden opgenomen zonder deze daadwerkelijk te maken:

`cargo package {{[-l|--list]}}`
