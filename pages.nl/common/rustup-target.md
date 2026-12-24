# rustup target

> Wijzig de ondersteunde doelen van een toolchain.
> Zonder de optie `--toolchain` gebruikt `rustup` de standaard-toolchain. Zie `rustup help toolchain` voor meer informatie over toolchains.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Voeg een doel toe aan een toolchain:

`rustup target add --toolchain {{toolchain}} {{doel}}`

- Verwijder een doel uit een toolchain:

`rustup target remove --toolchain {{toolchain}} {{doel}}`

- Toon beschikbare en geïnstalleerde doelen voor een toolchain:

`rustup target list --toolchain {{toolchain}}`

- Toon geïnstalleerde doelen voor een toolchain:

`rustup target list --toolchain {{toolchain}} --installed`
