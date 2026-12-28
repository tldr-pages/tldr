# cargo install

> Bouw en installeer een Rust-binary.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-install.html>.

- Installeer een pakket vanaf <https://crates.io> (de versie is optioneel - standaard de nieuwste):

`cargo install {{pakket}}@{{versie}}`

- Installeer een pakket uit de opgegeven Git-repository:

`cargo install --git {{repo_url}}`

- Bouw vanaf de opgegeven branch/tag/commit bij het installeren uit een Git-repository:

`cargo install --git {{repo_url}} --{{branch|tag|rev}} {{branchnaam|tag|commit_hash}}`

- Installeer een pakket uit een lokale map:

`cargo install --path {{pad/naar/pakket}}`

- Toon alle geïnstalleerde pakketten en hun versies:

`cargo install --list`
