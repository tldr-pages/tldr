# cargo report

> Toon verschillende soorten rapporten.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-report.html>.

- Toon een rapport van crates die uiteindelijk niet meer zullen compileren:

`cargo report future-incompatibilities`

- Toon een rapport met het opgegeven door Cargo gegenereerde ID:

`cargo report future-incompatibilities --id {{rapport_id}}`

- Toon een rapport voor het opgegeven pakket:

`cargo report future-incompatibilities {{[-p|--package]}} {{pakket}}`
