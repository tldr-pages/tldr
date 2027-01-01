# git checkout-index

> Kopieer bestanden van de index naar de werkmap.
> Meer informatie: <https://git-scm.com/docs/git-checkout-index>.

- Herstel alle bestanden die sinds de laatste commit zijn verwijderd:

`git checkout-index {{[-a|--all]}}`

- Herstel alle bestanden die sinds de laatste commit zijn verwijderd of gewijzigd:

`git checkout-index {{[-a|--all]}} {{[-f|--force]}}`

- Herstel alle bestanden die sinds de laatste commit zijn gewijzigd en negeer verwijderde bestanden:

`git checkout-index {{[-a|--all]}} {{[-f|--force]}} {{[-n|--no-create]}}`

- Exporteer een kopie van de hele tree bij de laatste commit naar de opgegeven map (de afsluitende schuine streep is belangrijk):

`git checkout-index {{[-a|--all]}} {{[-f|--force]}} --prefix {{pad/naar/exportmap}}/`
