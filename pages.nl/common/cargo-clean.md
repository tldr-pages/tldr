# cargo clean

> Verwijder gegenereerde artefacten in de map `target`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-clean.html>.

- Verwijder de volledige map `target`:

`cargo clean`

- Verwijder documentatieartefacten (de map `target/doc`):

`cargo clean --doc`

- Verwijder releaseartefacten (de map `target/release`):

`cargo clean {{[-r|--release]}}`

- Verwijder artefacten in de map van het opgegeven profiel (in dit geval `target/debug`):

`cargo clean --profile {{dev}}`
