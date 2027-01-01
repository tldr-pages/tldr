# gh variable

> Beheer GitHub Actions- en Dependabot-variabelen.
> Meer informatie: <https://cli.github.com/manual/gh_variable>.

- Toon variabelen van de huidige repository:

`gh variable {{[ls|list]}}`

- Toon variabelen van een specifieke organisatie:

`gh variable {{[ls|list]}} {{[-o|--org]}} {{organisatie}}`

- Haal een variabele van de huidige repository op:

`gh variable get {{naam}}`

- Stel een variabele in voor de huidige repository (de gebruiker wordt om de waarde gevraagd):

`gh variable set {{naam}}`

- Stel een variabele in voor een deploymentomgeving in de huidige repository:

`gh variable set {{naam}} {{[-e|--env]}} {{omgeving_naam}}`

- Stel een organisatievariabele in die voor alle repositories zichtbaar is:

`gh variable set {{naam}} {{[-o|--org]}} {{organisatie}} {{[-v|--visibility]}} all`

- Stel meerdere variabelen in vanuit een dotenv-bestand:

`gh variable set {{[-f|--env-file]}} {{pad/naar/bestand.env}}`

- Verwijder een variabele van de huidige repository:

`gh variable delete {{naam}}`
