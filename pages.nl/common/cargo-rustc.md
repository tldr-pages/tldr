# cargo rustc

> Compileer een Rust-pakket. Vergelijkbaar met `cargo build`, maar je kunt extra opties aan de compiler doorgeven.
> Zie `rustc --help` voor alle beschikbare opties.
> Zie ook: `rustc`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-rustc.html>.

- Bouw het pakket en geef opties door aan `rustc`:

`cargo rustc -- {{rustc_opties}}`

- Bouw artefacten in releasemodus, met optimalisaties:

`cargo rustc {{[-r|--release]}}`

- Compileer met architectuurspecifieke optimalisaties voor de huidige CPU:

`cargo rustc {{[-r|--release]}} -- {{[-C|--codegen]}} target-cpu=native`

- Compileer met snelheidsoptimalisaties:

`cargo rustc -- {{[-C|--codegen]}} opt-level={{1|2|3}}`

- Compileer met [s]ize-optimalisaties (`z` schakelt ook loopvectorisatie uit):

`cargo rustc -- {{[-C|--codegen]}} opt-level={{s|z}}`

- Controleer of je pakket unsafe-code gebruikt:

`cargo rustc --lib -- -D unsafe-code`

- Bouw een specifiek pakket:

`cargo rustc {{[-p|--package]}} {{pakket}}`

- Bouw alleen de opgegeven binary:

`cargo rustc --bin {{naam}}`
