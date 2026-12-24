# rustup set

> Wijzig `rustup`-instellingen.
> Meer informatie: <https://rust-lang.github.io/rustup/>.

- Stel de standaard host triple in:

`rustup set default-host {{host_triple}}`

- Stel het standaardprofiel in (`minimal` bevat alleen `rustc`, `rust-std` en `cargo`, terwijl `default` ook `rust-docs`, `rustfmt` en `clippy` toevoegt):

`rustup set profile {{minimal|default}}`

- Stel in of `rustup` zichzelf moet bijwerken bij het uitvoeren van `rustup update`:

`rustup set auto-self-update {{enable|disable|check-only}}`
