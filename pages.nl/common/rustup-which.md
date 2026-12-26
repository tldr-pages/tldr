# rustup which

> Toon welk binair bestand wordt uitgevoerd voor een commando dat door `rustup` wordt beheerd.
> Net als `which`, maar zoekt in een Rust-toolchain in plaats van in `$PATH`.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Toon het pad naar het binaire bestand in de standaard-toolchain:

`rustup which {{commando}}`

- Toon het pad naar het binaire bestand in de opgegeven toolchain (zie `rustup help toolchain` voor meer informatie):

`rustup which --toolchain {{toolchain}} {{commando}}`
