# csvsort

> Ordina le righe di di file CSV.
> Incluso in csvkit.
> Maggiori informazioni: <https://csvkit.readthedocs.io/en/latest/scripts/csvsort.html>.

- Ordina un file CSV secondo la colonna 9:

`csvsort {{[-c|--columns]}} 9 {{data.csv}}`

- Ordina un file CSV secondo la colonna "name" in ordine decrescente:

`csvsort {{[-r|--reverse]}} {{[-c|--columns]}} name {{data.csv}}`

- Ordina un file CSV secondo la colonna 2 e secondo la 4:

`csvsort {{[-c|--columns]}} 2,4 {{data.csv}}`

- Ordina un file CSV senza inferire il tipo dei dati:

`csvsort {{[-I|--no-inference]}} {{[-c|--columns]}} {{colonne}} {{data.csv}}`
