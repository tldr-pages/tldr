# cargo locate-project

> Toon het volledige pad naar het `Cargo.toml`-manifest van een project.
> Als het project deel uitmaakt van een werkruimte, wordt het manifest van het project getoond in plaats van dat van de werkruimte.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-locate-project.html>.

- Toon het JSON-object met het volledige pad naar het `Cargo.toml`-manifest:

`cargo locate-project`

- Toon het projectpad in het opgegeven formaat:

`cargo locate-project --message-format {{plain|json}}`

- Toon het `Cargo.toml`-manifest in de hoofdmap van de werkruimte in plaats van dat van het huidige werkruimtelid:

`cargo locate-project --workspace`

- Toon het `Cargo.toml`-manifest van een specifieke map:

`cargo locate-project --manifest-path {{pad/naar/Cargo.toml}}`
