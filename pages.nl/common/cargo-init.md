# cargo init

> Maak een nieuw Cargo-pakket aan.
> Equivalent van `cargo new`, maar het opgeven van een map is optioneel.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-init.html>.

- Initialiseer een Rust-project met een binair doel in de huidige map:

`cargo init`

- Initialiseer een Rust-project met een binair doel in de opgegeven map:

`cargo init {{pad/naar/map}}`

- Initialiseer een Rust-project met een bibliotheekdoel in de huidige map:

`cargo init --lib`

- Initialiseer een versiebeheerrepository in de projectmap (standaard: `git`):

`cargo init --vcs {{git|hg|pijul|fossil|none}}`

- Stel de pakketnaam in (standaard: mapnaam):

`cargo init --name {{naam}}`
