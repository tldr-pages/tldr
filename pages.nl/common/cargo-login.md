# cargo login

> Sla een API-token van de registry lokaal op.
> Het token wordt gebruikt om te authenticeren bij een pakketregistry. Je kunt het verwijderen met `cargo logout`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-login.html>.

- Voeg een API-token toe aan de lokale opslag voor inloggegevens (in `$CARGO_HOME/credentials.toml`):

`cargo login`

- Gebruik de opgegeven registry (registrynamen kunnen in de configuratie worden gedefinieerd - de standaard is <https://crates.io>):

`cargo login --registry {{naam}}`
