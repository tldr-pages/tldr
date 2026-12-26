# jj sparse

> Beheer welke paden uit de werkkopie-commit aanwezig zijn in de werkkopie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-sparse>.

- Toon de patronen die momenteel in de werkkopie aanwezig zijn:

`jj sparse list`

- Open een editor om de sparse-patronen bij te werken:

`jj sparse edit`

- Zet de patronen terug zodat alle bestanden in de werkkopie zijn opgenomen:

`jj sparse reset`

- Sluit alle bestanden uit de werkkopie uit:

`jj sparse set --clear`

- Werk de patronen bij zodat alleen de opgegeven paden zijn opgenomen:

`jj sparse set --clear --add {{pad/naar/map}}`

- Voeg een pad toe aan de werkkopie:

`jj sparse set --add {{pad/naar/map}}`

- Voeg meerdere paden toe aan de werkkopie:

`jj sparse set --add {{pad/naar/map1}} --add {{pad/naar/map2}}`

- Verwijder een pad uit de werkkopie:

`jj sparse set --remove {{pad/naar/map}}`
