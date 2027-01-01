# git apply

> Pas een patch toe op bestanden en/of de index zonder een commit aan te maken.
> Zie ook: `git am`.
> Meer informatie: <https://git-scm.com/docs/git-apply>.

- Toon berichten over de gepatchte bestanden:

`git apply {{[-v|--verbose]}} {{pad/naar/bestand}}`

- Pas toe en voeg de gepatchte bestanden toe aan de index:

`git apply --index {{pad/naar/bestand}}`

- Pas een extern patchbestand toe:

`curl {{[-L|--location]}} {{https://example.com/file.patch}} | git apply`

- Toon diffstat voor de invoer en pas de patch toe:

`git apply --stat --apply {{pad/naar/bestand}}`

- Pas de patch omgekeerd toe:

`git apply {{[-R|--reverse]}} {{pad/naar/bestand}}`

- Sla het patchresultaat op in de index zonder de werkmap te wijzigen:

`git apply --cached {{pad/naar/bestand}}`
