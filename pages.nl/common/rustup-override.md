# rustup override

> Wijzig toolchain-overschrijvingen per map.
> Zie `rustup help toolchain` voor meer informatie over toolchains.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Toon toolchain-overschrijvingen per map:

`rustup override list`

- Stel de overschrijvende toolchain voor de huidige map in (d.w.z. laat `rustup` `cargo`, `rustc`, enz. uit een specifieke toolchain uitvoeren binnen die map):

`rustup override set {{toolchain}}`

- Verwijder de toolchain-overschrijving voor de huidige map:

`rustup override unset`

- Verwijder alle toolchain-overschrijvingen voor mappen die niet meer bestaan:

`rustup override unset --nonexistent`
