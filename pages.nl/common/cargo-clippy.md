# cargo clippy

> Een verzameling lints om veelgemaakte fouten op te sporen en je Rust-code te verbeteren.
> Meer informatie: <https://github.com/rust-lang/rust-clippy>.

- Voer controles uit op de code in de huidige map:

`cargo clippy`

- Vereis dat `Cargo.lock` up-to-date is:

`cargo clippy --locked`

- Voer controles uit op alle pakketten in de werkruimte:

`cargo clippy --workspace`

- Voer controles uit voor een pakket:

`cargo clippy --package {{pakket}}`

- Voer controles uit voor een lintgroep (zie <https://rust-lang.github.io/rust-clippy/stable/index.html#?groups=cargo,complexity,correctness,deprecated,nursery,pedantic,perf,restriction,style,suspicious>):

`cargo clippy -- {{[-W|--warn]}} clippy::{{lintgroep}}`

- Behandel waarschuwingen als fouten:

`cargo clippy -- {{[-D|--deny]}} warnings`

- Voer controles uit en negeer waarschuwingen:

`cargo clippy -- {{[-A|--allow]}} warnings`

- Pas Clippy-suggesties automatisch toe:

`cargo clippy --fix`
