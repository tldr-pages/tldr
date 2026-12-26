# rustup-init.sh

> Script om `rustup` en de Rust-toolchain te installeren.
> Meer informatie: <https://forge.rust-lang.org/infra/other-installation-methods.html#rustup>.

- Download en voer `rustup-init` uit om `rustup` en de standaard Rust-toolchain te installeren:

`curl https://sh.rustup.rs {{[-sSf|--silent --show-error --fail]}} | sh -s`

- Download en voer `rustup-init` uit en geef er argumenten aan mee:

`curl https://sh.rustup.rs {{[-sSf|--silent --show-error --fail]}} | sh -s -- {{argumenten}}`

- Voer `rustup-init` uit en geef extra componenten of doelen op om te installeren:

`rustup-init.sh --target {{doel}} --component {{component}}`

- Voer `rustup-init` uit en geef de standaard te installeren toolchain op:

`rustup-init.sh --default-toolchain {{toolchain}}`

- Voer `rustup-init` uit zonder een toolchain te installeren:

`rustup-init.sh --default-toolchain {{none}}`

- Voer `rustup-init` uit en geef een installatieprofiel op:

`rustup-init.sh --profile {{minimal|default|complete}}`

- Voer `rustup-init` uit zonder om bevestiging te vragen:

`rustup-init.sh -y`
