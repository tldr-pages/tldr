# cargo remove

> Verwijder afhankelijkheden uit het `Cargo.toml`-manifest van een Rust-project.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-remove.html>.

- Verwijder een afhankelijkheid uit het huidige project:

`cargo remove {{afhankelijkheid}}`

- Verwijder een ontwikkel- of build-afhankelijkheid:

`cargo remove --{{dev|build}} {{afhankelijkheid}}`

- Verwijder een afhankelijkheid van het opgegeven doelplatform:

`cargo remove --target {{doel}} {{afhankelijkheid}}`
