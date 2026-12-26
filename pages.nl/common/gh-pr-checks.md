# gh pr checks

> Bekijk CI-checks van een GitHub pull request.
> Meer informatie: <https://cli.github.com/manual/gh_pr_checks>.

- Toon de checks voor de pull request van de huidige branch:

`gh pr checks`

- Toon de checks voor een specifieke pull request:

`gh pr checks {{pr_nummer}}`

- Volg de checks en werk ze in realtime bij tot ze klaar zijn:

`gh pr checks {{pr_nummer}} --watch`

- Toon alleen verplichte checks:

`gh pr checks {{pr_nummer}} --required`
