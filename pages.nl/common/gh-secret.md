# gh secret

> Beheer GitHub-secrets.
> Meer informatie: <https://cli.github.com/manual/gh_secret>.

- Toon secretnamen van de huidige repository:

`gh secret {{[ls|list]}}`

- Toon secretnamen van een specifieke organisatie:

`gh secret {{[ls|list]}} {{[-o|--org]}} {{organisatie}}`

- Toon secretnamen van een specifieke repository:

`gh secret {{[ls|list]}} {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Stel een secret in voor de huidige repository (de gebruiker wordt om de waarde gevraagd):

`gh secret set {{naam}}`

- Stel een secret in vanuit een bestand voor de huidige repository:

`gh <{{pad/naar/bestand}} secret set {{naam}}`

- Stel een organisatiesecret in voor specifieke repositories:

`gh secret set {{naam}} {{[-o|--org]}} {{organisatie}} {{[-r|--repos]}} {{repository1,repository2}}`

- Verwijder een secret van de huidige repository:

`gh secret remove {{naam}}`

- Verwijder een secret van een specifieke organisatie:

`gh secret remove {{naam}} {{[-o|--org]}} {{organisatie}}`
