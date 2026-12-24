# cargo logout

> Verwijder een API-token van de registry lokaal.
> Het token wordt gebruikt om te authenticeren bij een pakketregistry. Je kunt het weer toevoegen met `cargo login`.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-logout.html>.

- Verwijder een API-token uit de lokale opslag voor inloggegevens (in `$CARGO_HOME/credentials.toml`):

`cargo logout`

- Gebruik de opgegeven registry (registrynamen kunnen in de configuratie worden gedefinieerd - de standaard is <https://crates.io>):

`cargo logout --registry {{naam}}`
