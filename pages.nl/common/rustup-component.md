# rustup component

> Wijzig de geïnstalleerde componenten van een toolchain.
> Zonder de optie `--toolchain` gebruikt `rustup` de standaardtoolchain. Zie `rustup help toolchain` voor meer informatie over toolchains.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Voeg een component toe aan een toolchain:

`rustup component add --toolchain {{toolchain}} {{component}}`

- Verwijder een component uit een toolchain:

`rustup component remove --toolchain {{toolchain}} {{component}}`

- Toon geïnstalleerde en beschikbare componenten van een toolchain:

`rustup component list --toolchain {{toolchain}}`

- Toon geïnstalleerde componenten van een toolchain:

`rustup component list --toolchain {{toolchain}} --installed`
