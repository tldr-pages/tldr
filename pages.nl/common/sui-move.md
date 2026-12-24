# sui move

> Werk met Move-broncode.
> Meer informatie: <https://docs.sui.io/references/cli/move>.

- Maak een nieuw Move-project aan in de opgegeven map:

`sui move new {{projectnaam}}`

- Test het Move-project in de huidige map:

`sui move test`

- Test met dekking en haal een samenvatting op:

`sui move test --coverage; sui move coverage summary`

- Zoek uit welke delen van je code door tests worden gedekt (d.w.z. verklaar dekkingsresultaten):

`sui move coverage source --module {{modulenaam}}`

- Bouw het Move-project in de huidige map:

`sui move build`

- Bouw het Move-project vanaf het opgegeven pad:

`sui move build --path {{pad/naar/pakket}}`

- Migreer naar Move 2024 voor het pakket op het opgegeven pad:

`sui move migrate {{pad/naar/pakket}}`
