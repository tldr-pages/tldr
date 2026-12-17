# cargo check

> Controleer een lokaal pakket en al zijn afhankelijkheden op fouten.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-check.html>.

- Controleer het huidige pakket:

`cargo {{[c|check]}}`

- Controleer alle tests:

`cargo {{[c|check]}} --tests`

- Controleer de integratietests in `tests/integration_test1.rs`:

`cargo {{[c|check]}} --test {{integratietest1}}`

- Controleer het huidige pakket met de features `feature1` en `feature2`:

`cargo {{[c|check]}} {{[-F|--features]}} {{functie1,functie2}}`

- Controleer het huidige pakket met standaardfeatures uitgeschakeld:

`cargo {{[c|check]}} --no-default-features`
