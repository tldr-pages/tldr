# cargo publish

> Upload een pakket naar een registry.
> Opmerking: je moet een authenticatietoken toevoegen met `cargo login` voordat je een pakket publiceert.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-publish.html>.

- Voer controles uit, maak een `.crate`-bestand aan en upload het naar de registry:

`cargo publish`

- Simuleer het publiceren, voer controles uit en maak een `.crate`-bestand aan zonder het te uploaden (equivalent van `cargo package`):

`cargo publish {{[-n|--dry-run]}}`

- Gebruik de opgegeven registry (registrynamen kunnen in de configuratie worden gedefinieerd - de standaard is <https://crates.io>):

`cargo publish --registry {{naam}}`
