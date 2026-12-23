# cargo fix

> Los lintwaarschuwingen van `rustc` automatisch op.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-fix.html>.

- Herstel code ook als deze al compilerfouten bevat:

`cargo fix --broken-code`

- Herstel code ook als de werkmap wijzigingen bevat:

`cargo fix --allow-dirty`

- Migreer een pakket naar de volgende Rust-editie:

`cargo fix --edition`

- Herstel de bibliotheek van het pakket:

`cargo fix --lib`

- Herstel de opgegeven integratietest:

`cargo fix --test {{naam}}`

- Herstel alle leden van de werkruimte:

`cargo fix --workspace`
