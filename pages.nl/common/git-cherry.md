# git cherry

> Zoek commits die nog niet upstream zijn toegepast.
> Meer informatie: <https://git-scm.com/docs/git-cherry>.

- Toon commits (en hun berichten) met equivalente commits upstream:

`git cherry {{[-v|--verbose]}}`

- Geef een andere upstream en branch op:

`git cherry {{origin}} {{branch_naam}}`

- Beperk commits tot die na een opgegeven commit:

`git cherry {{origin}} {{branch_naam}} {{limiet_commit}}`
