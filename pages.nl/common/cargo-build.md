# cargo build

> Compileer een lokaal pakket en al zijn afhankelijkheden.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-build.html>.

- Bouw het pakket of de pakketten die zijn gedefinieerd door het manifestbestand `Cargo.toml` in het lokale pad:

`cargo {{[b|build]}}`

- Bouw artefacten in releasemodus, met optimalisaties:

`cargo {{[b|build]}} {{[-r|--release]}}`

- Vereis dat `Cargo.lock` up-to-date is:

`cargo {{[b|build]}} --locked`

- Bouw alle pakketten in de werkruimte:

`cargo {{[b|build]}} --workspace`

- Bouw een specifiek pakket:

`cargo {{[b|build]}} {{[-p|--package]}} {{pakket}}`

- Bouw alleen de opgegeven binary:

`cargo {{[b|build]}} --bin {{naam}}`

- Bouw alleen het opgegeven testdoel:

`cargo {{[b|build]}} --test {{testnaam}}`
