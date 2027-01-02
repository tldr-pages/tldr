# git summary

> Toon informatie over een Git-repository.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-summary>.

- Toon gegevens over een Git-repository:

`git summary`

- Toon gegevens over een Git-repository sinds een commit-ish:

`git summary {{commit|branch_naam|tag_naam}}`

- Toon gegevens over een Git-repository en voeg committers met verschillende e-mailadressen samen tot één statistiek per auteur:

`git summary --dedup-by-email`

- Toon gegevens over een Git-repository met het aantal door elke bijdrager gewijzigde regels:

`git summary --line`
