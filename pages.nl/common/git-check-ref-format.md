# git check-ref-format

> Controleer of een referentienaam geldig is en sluit af met een status ongelijk aan nul als dat niet zo is.
> Meer informatie: <https://git-scm.com/docs/git-check-ref-format>.

- Controleer het formaat van de opgegeven referentienaam:

`git check-ref-format {{refs/head/refname}}`

- Toon de naam van de laatst uitgecheckte branch:

`git check-ref-format --branch @{-1}`

- Normaliseer een refname:

`git check-ref-format --normalize {{refs/head/refname}}`
