# cargo rustdoc

> Bouw de documentatie van Rust-pakketten.
> Vergelijkbaar met `cargo doc`, maar je kunt opties aan `rustdoc` doorgeven. Zie `rustdoc --help` voor alle beschikbare opties.
> Zie ook: `rustdoc`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-rustdoc.html>.

- Geef opties door aan `rustdoc`:

`cargo rustdoc -- {{rustdoc_opties}}`

- Waarschuw over een documentatielint:

`cargo rustdoc -- {{[-W|--warn]}} rustdoc::{{lintnaam}}`

- Negeer een documentatielint:

`cargo rustdoc -- {{[-A|--allow]}} rustdoc::{{lintnaam}}`

- Documenteer de bibliotheek van het pakket:

`cargo rustdoc --lib`

- Documenteer de opgegeven binary:

`cargo rustdoc --bin {{naam}}`

- Documenteer het opgegeven voorbeeld:

`cargo rustdoc --example {{naam}}`

- Documenteer de opgegeven integratietest:

`cargo rustdoc --test {{naam}}`
