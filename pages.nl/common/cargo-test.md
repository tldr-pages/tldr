# cargo test

> Voer de unit- en integratietests van een Rust-pakket uit.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-test.html>.

- Voer alleen tests uit waarvan de naam een specifieke tekenreeks bevat:

`cargo {{[t|test]}} {{testnaam}}`

- Stel het aantal gelijktijdig draaiende testgevallen in:

`cargo {{[t|test]}} -- --test-threads {{aantal}}`

- Test artefacten in releasemodus, met optimalisaties:

`cargo {{[t|test]}} {{[-r|--release]}}`

- Test alle pakketten in de werkruimte:

`cargo {{[t|test]}} --workspace`

- Voer tests uit voor een specifiek pakket:

`cargo {{[t|test]}} {{[-p|--package]}} {{pakket}}`

- Voer tests uit zonder de uitvoer van de testuitvoeringen te verbergen:

`cargo {{[t|test]}} -- --nocapture`
