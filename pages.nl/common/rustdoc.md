# rustdoc

> Genereer documentatie voor een Rust-crate.
> Meer informatie: <https://doc.rust-lang.org/stable/rustdoc/>.

- Genereer documentatie vanuit de root van de crate:

`rustdoc {{src/lib.rs}}`

- Geef een naam voor het project op:

`rustdoc {{src/lib.rs}} --crate-name {{naam}}`

- Genereer documentatie uit Markdown-bestanden:

`rustdoc {{pad/naar/bestand.md}}`

- Geef de uitvoermap op:

`rustdoc {{src/lib.rs}} {{[-o|--out-dir]}} {{pad/naar/uitvoermap}}`

- Toon de help:

`rustdoc {{[-h|--help]}}`
