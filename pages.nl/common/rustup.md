# rustup

> Installeer, beheer en werk Rust-toolchains bij.
> Sommige subcommando's zoals `toolchain`, `target`, `update`, enz. hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Installeer de nightly-toolchain voor je systeem:

`rustup install nightly`

- Schakel de standaard-toolchain over naar nightly, zodat de commando's `cargo` en `rustc` deze gebruiken:

`rustup default nightly`

- Gebruik de nightly-toolchain binnen het huidige project, maar laat de globale instellingen ongewijzigd:

`rustup override set nightly`

- Werk alle toolchains bij:

`rustup update`

- Toon geïnstalleerde toolchains:

`rustup show`

- Voer `cargo build` uit met een bepaalde toolchain:

`rustup run {{toolchain}} cargo build`

- Open de lokale Rust-documentatie in de standaardwebbrowser:

`rustup doc`
