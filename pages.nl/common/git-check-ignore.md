# git check-ignore

> Analyseer en debug Git-ignore/exclude-bestanden (`.gitignore`).
> Meer informatie: <https://git-scm.com/docs/git-check-ignore>.

- Controleer of een bestand of map genegeerd wordt:

`git check-ignore {{pad/naar/bestand_of_map}}`

- Controleer of meerdere bestanden of mappen genegeerd worden:

`git check-ignore {{pad/naar/bestand_of_map1 pad/naar/bestand_of_map2 ...}}`

- Gebruik padnamen, één per regel, van `stdin`:

`git <{{pad/naar/bestandslijst}} check-ignore --stdin`

- Controleer de index niet (handig om te debuggen waarom paden gevolgd worden en niet genegeerd):

`git check-ignore --no-index {{pad/naar/bestand_of_map1 pad/naar/bestand_of_map2 ...}}`

- Neem details over het overeenkomende patroon voor elk pad op:

`git check-ignore {{[-v|--verbose]}} {{pad/naar/bestand_of_map1 pad/naar/bestand_of_map2 ...}}`
