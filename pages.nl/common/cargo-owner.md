# cargo owner

> Beheer de eigenaren van een crate in de registry.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-owner.html>.

- Nodig de opgegeven gebruiker of het opgegeven team uit als eigenaar:

`cargo owner {{[-a|--add]}} {{gebruikersnaam|github:org_naam:team_naam}} {{crate}}`

- Verwijder de opgegeven gebruiker of het opgegeven team als eigenaar:

`cargo owner {{[-r|--remove]}} {{gebruikersnaam|github:org_naam:team_naam}} {{crate}}`

- Toon de eigenaren van een crate:

`cargo owner {{[-l|--list]}} {{crate}}`

- Gebruik de opgegeven registry (registrynamen kunnen in de configuratie worden gedefinieerd - de standaard is <https://crates.io>):

`cargo owner --registry {{naam}}`
