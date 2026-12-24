# cargo msrv

> Beheer de Minimum Supported Rust Version (MSRV) van een project.
> Opmerking: dit is geen ingebouwd Cargo-commando, je moet het eerst installeren.
> Meer informatie: <https://gribnau.dev/cargo-msrv/>.

- Toon de MSRV's van afhankelijkheden (zoals opgegeven in hun `Cargo.toml`):

`cargo msrv list`

- Zoek de MSRV van het project door het met verschillende toolchains te compileren:

`cargo msrv find`

- Toon de MSRV van het project zoals opgegeven in `Cargo.toml`:

`cargo msrv show`

- Stel de MSRV in `Cargo.toml` in op een opgegeven Rust-versie:

`cargo msrv set {{versie}}`

- Controleer of de MSRV haalbaar is door het project met de opgegeven versie van Rust te compileren:

`cargo msrv verify`
