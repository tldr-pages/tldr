# gh pr merge

> Voeg een GitHub pull request samen.
> Meer informatie: <https://cli.github.com/manual/gh_pr_merge>.

- Voeg de pull request die bij de huidige branch hoort interactief samen:

`gh pr merge`

- Voeg de huidige branch samen met de opgegeven pull request:

`gh pr merge {{pr_nummer}} {{[-m|--merge]}}`

- Squash en voeg een pull request samen en verwijder daarna de branch:

`gh pr merge {{pr_nummer}} {{[-sd|--squash --delete-branch]}}`

- Rebase en voeg samen:

`gh pr merge {{pr_nummer}} {{[-r|--rebase]}}`

- Schakel automatisch samenvoegen in (squash):

`gh pr merge {{pr_nummer}} --auto {{[-s|--squash]}}`

- Voeg samen met beheerdersrechten (indien toegestaan):

`gh pr merge {{pr_nummer}} --admin`
