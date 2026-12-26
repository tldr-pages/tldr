# b4 am

> Haal patches op uit een public-inbox-archief en bereid ze voor om toe te passen met `git am`.
> Meer informatie: <https://b4.docs.kernel.org/en/latest/maintainer/am-shazam.html>.

- Haal patches op uit een thread en bereid ze voor op `git am`:

`b4 am {{bericht_id}}`

- Haal patches op en voeg aan elke commit zowel je eigen `Signed-off-by`-trailer als een `Link:`-trailer toe:

`b4 am {{[-sl|--add-my-sob --add-link]}} {{bericht_id}}`

- Haal patches op en bereid ze voor met ondersteuning voor een driewegsmerge om conflicten op te lossen:

`b4 am {{[-3|--prep-3way]}} {{bericht_id}}`

- Kies een deelverzameling patches (bijv. patches 1-3 en 5) uit een serie (cherry-pick):

`b4 am {{[-P|--cherry-pick]}} {{1-3,5}} {{bericht_id}}`

- Haal patches op en voer lokale controles uit op elke patch:

`b4 am --check {{bericht_id}}`

- Sla de uitvoer-mailbox op in een specifieke map:

`b4 am {{[-o|--outdir]}} {{pad/naar/map}} {{bericht_id}}`
