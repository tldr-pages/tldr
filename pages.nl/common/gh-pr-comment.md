# gh pr comment

> Voeg een opmerking toe aan een GitHub pull request.
> Meer informatie: <https://cli.github.com/manual/gh_pr_comment>.

- Plaats een opmerking bij de pull request van de huidige branch:

`gh pr comment {{[-b|--body]}} "{{LGTM}}"`

- Plaats een opmerking bij een specifieke pull request:

`gh pr comment {{123}} {{[-b|--body]}} "{{Bedankt!}}"`

- Plaats een opmerking vanuit een bestand:

`gh pr comment {{123}} {{[-F|--body-file]}} {{pad/naar/bestand.txt}}`

- Open de editor om een opmerking met meerdere regels te schrijven:

`gh pr comment {{123}}`
