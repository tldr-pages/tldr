# gh api

> Doe geauthenticeerde HTTP-verzoeken aan de GitHub API en toon het antwoord.
> Meer informatie: <https://cli.github.com/manual/gh_api>.

- Toon de releases van de huidige repository in JSON-formaat:

`gh api repos/:owner/:repo/releases`

- Maak een reactie aan op een specifiek issue:

`gh api {{[-H|--header]}} {{Accept:application/vnd.github.squirrel-girl-preview+json}} {{[-f|--raw-field]}} '{{content=+1}}' {{repos/:owner/:repo/issues/123/reactions}}`

- Toon het resultaat van een GraphQL-query in JSON-formaat:

`gh api graphql {{[-F|--field]}} {{name=':repo'}} {{[-f|--raw-field]}} '{{query}}'`

- Verstuur een verzoek met een aangepaste HTTP-methode:

`gh api {{[-X|--method]}} {{POST}} {{endpoint}}`

- Neem de HTTP-responsheaders op in de uitvoer:

`gh api {{[-i|--include]}} {{endpoint}}`

- Toon de body van het antwoord niet:

`gh api --silent {{endpoint}}`

- Verstuur een verzoek naar een specifieke GitHub Enterprise Server:

`gh api --hostname {{github.example.com}} {{endpoint}}`

- Toon de help van het subcommando:

`gh api --help`
