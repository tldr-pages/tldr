# gh secret set

> Maak GitHub-secrets aan of werk ze bij.
> Meer informatie: <https://cli.github.com/manual/gh_secret_set>.

- Stel een secret in voor de huidige repository (de gebruiker wordt om de waarde gevraagd):

`gh secret set {{naam}}`

- Stel een secret in vanuit een bestand voor de huidige repository:

`gh <{{pad/naar/bestand}} secret set {{naam}}`

- Stel een secret in voor een specifieke repository:

`gh secret set {{naam}} {{[-b|--body]}} {{waarde}} {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Stel een organisatiesecret in voor specifieke repositories:

`gh secret set {{naam}} {{[-o|--org]}} {{organisatie}} {{[-r|--repos]}} "{{repository1,repository2,...}}"`

- Stel een organisatiesecret in met een specifieke zichtbaarheid:

`gh secret set {{naam}} {{[-o|--org]}} {{organisatie}} {{[-v|--visibility]}} {{all|private|selected}}`
