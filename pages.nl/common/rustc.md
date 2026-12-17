# rustc

> De Rust-compiler.
> Rust-projecten gebruiken meestal `cargo` in plaats van `rustc` rechtstreeks aan te roepen.
> Meer informatie: <https://doc.rust-lang.org/stable/rustc/>.

- Compileer een binaire crate:

`rustc {{pad/naar/main.rs}}`

- Compileer met optimalisaties (`s` betekent optimaliseren op binaire grootte; `z` is hetzelfde met nog meer optimalisaties):

`rustc {{[-C|--codegen]}} lto {{[-C|--codegen]}} opt-level={{0|1|2|3|s|z}} {{pad/naar/main.rs}}`

- Compileer met debuginformatie:

`rustc {{[-g|--codegen debuginfo=2]}} {{pad/naar/main.rs}}`

- Leg een foutmelding uit:

`rustc --explain {{foutcode}}`

- Compileer met architectuurspecifieke optimalisaties voor de huidige CPU:

`rustc {{[-C|--codegen]}} target-cpu={{native}} {{pad/naar/main.rs}}`

- Toon de lijst met doelen (Opmerking: je moet eerst een doel toevoegen met `rustup` om ervoor te kunnen compileren):

`rustc --print target-list`

- Compileer voor een specifiek doel:

`rustc --target {{doeltriple}} {{pad/naar/main.rs}}`

- Toon de help:

`rustc {{[-h|--help]}}`
