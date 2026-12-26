# cargo tree

> Toon een boomweergave van een afhankelijkheidsgraaf.
> Opmerking: in de boom zijn afhankelijkheden van pakketten die met `(*)` zijn gemarkeerd al elders in de graaf getoond en worden dus niet herhaald.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-tree.html>.

- Toon een afhankelijkheidsboom van het huidige project:

`cargo tree`

- Toon alleen afhankelijkheden tot de opgegeven diepte (bijv. bij `n` gelijk aan 1 alleen directe afhankelijkheden):

`cargo tree --depth {{n}}`

- Toon het opgegeven pakket (en zijn afhankelijkheden) niet in de boom:

`cargo tree --prune {{pakketspec}}`

- Toon alle voorkomens van herhaalde afhankelijkheden:

`cargo tree --no-dedupe`

- Toon alleen normale/build-/ontwikkelafhankelijkheden:

`cargo tree {{[-e|--edges]}} {{normal|build|dev}}`
