# cargo add

> Voeg afhankelijkheden toe aan het `Cargo.toml`-manifest van een Rust-project.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-add.html>.

- Voeg de nieuwste versie van een afhankelijkheid toe aan het huidige project:

`cargo add {{afhankelijkheid}}`

- Voeg een specifieke versie van een afhankelijkheid toe:

`cargo add {{afhankelijkheid}}@{{versie}}`

- Voeg een afhankelijkheid toe en schakel een of meer specifieke features in:

`cargo add {{afhankelijkheid}} {{[-F|--features]}} {{functie_1,functie_2,...}}`

- Voeg een optionele afhankelijkheid toe, die dan als feature van de crate wordt aangeboden:

`cargo add {{afhankelijkheid}} --optional`

- Voeg een lokale crate als afhankelijkheid toe:

`cargo add --path {{pad/naar/crate_map}}`

- Voeg een ontwikkel- of build-afhankelijkheid toe:

`cargo add {{afhankelijkheid}} --{{dev|build}}`

- Voeg een afhankelijkheid toe met alle standaardfeatures uitgeschakeld:

`cargo add {{afhankelijkheid}} --no-default-features`
