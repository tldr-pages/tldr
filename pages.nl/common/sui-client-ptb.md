# sui client ptb

> Maak, onderteken en voer programmeerbare transactieblokken uit.
> Meer informatie: <https://docs.sui.io/references/cli/ptb>.

- Roep een Move-functie aan vanuit een pakket en module:

`sui client ptb --move-call p::m::f "<{{type}}>" args`

- Maak een Move-vector met twee elementen van het type u64:

`sui client ptb --make-move-vec "<u64>" "[1000,2000]"`

- Splits een gasmunt en draag deze over aan een adres:

`sui client ptb --split-coins gas "[1000]" --assign new_coins --transfer-objects "[new_coins]" @{{adres}}`

- Draag een object over aan een adres:

`sui client ptb --transfer-objects "[{{object_id}}]" @{{adres}}`

- Publiceer een Move-pakket en draag de upgrade-capability over aan de afzender:

`sui client ptb --move-call sui::tx_context::sender --assign sender --publish "." --assign upgrade_cap --transfer-objects "[upgrade_cap]" sender`
