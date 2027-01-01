# git shortlog

> Vat de uitvoer van `git log` samen.
> Meer informatie: <https://git-scm.com/docs/git-shortlog>.

- Bekijk een samenvatting van alle gemaakte commits, alfabetisch gegroepeerd op auteursnaam:

`git shortlog`

- Bekijk een samenvatting van alle gemaakte commits, gesorteerd op het aantal commits:

`git shortlog {{[-n|--numbered]}}`

- Bekijk een samenvatting van alle gemaakte commits, gegroepeerd op committeridentiteit (naam en e-mailadres):

`git shortlog {{[-c|--committer]}}`

- Bekijk een samenvatting van de laatste 5 commits (d.w.z. geef een revisiereeks op):

`git shortlog HEAD~5..HEAD`

- Toon alle gebruikers, e-mailadressen en het aantal commits in de huidige branch:

`git shortlog {{[-sne|--summary --numbered --email]}}`

- Toon alle gebruikers, e-mailadressen en het aantal commits in alle branches:

`git shortlog {{[-sne|--summary --numbered --email]}} --all`
