# cargo update

> Werk afhankelijkheden bij zoals vastgelegd in `Cargo.lock`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-update.html>.

- Werk afhankelijkheden in `Cargo.lock` bij naar de nieuwst mogelijke versie:

`cargo update`

- Simuleer een update en toon wat er zou worden bijgewerkt zonder het lockbestand te schrijven:

`cargo update {{[-n|--dry-run]}}`

- Werk alleen de opgegeven afhankelijkheden bij:

`cargo update --package {{afhankelijkheid1}} --package {{afhankelijkheid2}} --package {{afhankelijkheid3}}`

- Stel een specifieke afhankelijkheid in op een specifieke versie:

`cargo update --package {{afhankelijkheid}} --precise {{1.2.3}}`
