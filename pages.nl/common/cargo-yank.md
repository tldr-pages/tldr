# cargo yank

> Verwijder een gepushte crate uit de index. Dit mag alleen worden gebruikt als je per ongeluk een ernstig kapotte crate hebt uitgebracht.
> Opmerking: hiermee worden geen gegevens verwijderd. De crate is na een yank nog steeds aanwezig - nieuwe projecten kunnen hem alleen niet meer gebruiken.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-yank.html>.

- Yank de opgegeven versie van een crate:

`cargo yank {{crate}}@{{versie}}`

- Maak een yank ongedaan (d.w.z. sta downloaden weer toe):

`cargo yank --undo {{crate}}@{{versie}}`

- Gebruik de opgegeven registry (registrynamen kunnen in de configuratie worden gedefinieerd - de standaard is <https://crates.io>):

`cargo yank --registry {{naam}} {{crate}}@{{versie}}`
