# rustfmt

> Formatteer Rust-broncode.
> Meer informatie: <https://github.com/rust-lang/rustfmt>.

- Formatteer een bestand en overschrijf het originele bestand ter plekke:

`rustfmt {{pad/naar/bron.rs}}`

- Controleer de opmaak van een bestand en toon eventuele wijzigingen in de console:

`rustfmt --check {{pad/naar/bron.rs}}`

- Maak een back-up van gewijzigde bestanden vóór het formatteren (het originele bestand krijgt de extensie `.bk`):

`rustfmt --backup {{pad/naar/bron.rs}}`

- Formatteer code met een specifieke Rust-stijleditie (opmaakregels), uitgebreid:

`rustfmt --style-edition {{2015|2018|2021|2024}} {{[-v|--verbose]}} {{pad/naar/bron1.rs pad/naar/bron2.rs ...}}`

- Formatteer code met een specifieke Rust-editie (taalfuncties en parsing):

`rustfmt --edition {{2015|2018|2021|2024}} {{pad/naar/bron1.rs pad/naar/bron2.rs ...}}`
