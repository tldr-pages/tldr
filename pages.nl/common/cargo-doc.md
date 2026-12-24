# cargo doc

> Bouw de documentatie van Rust-pakketten.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-doc.html>.

- Bouw de documentatie van het huidige project en alle afhankelijkheden:

`cargo {{[d|doc]}}`

- Bouw geen documentatie voor afhankelijkheden:

`cargo {{[d|doc]}} --no-deps`

- Bouw de documentatie en open deze in een browser:

`cargo {{[d|doc]}} --open`

- Bouw en bekijk de documentatie van een specifiek pakket:

`cargo {{[d|doc]}} --open {{[-p|--package]}} {{pakket}}`
