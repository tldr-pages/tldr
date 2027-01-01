# gh ssh-key

> Beheer GitHub SSH-sleutels.
> Meer informatie: <https://cli.github.com/manual/gh_ssh-key>.

- Toon SSH-sleutels van de momenteel geauthenticeerde gebruiker:

`gh ssh-key {{[ls|list]}}`

- Voeg een SSH-sleutel toe aan het account van de momenteel geauthenticeerde gebruiker:

`gh ssh-key add {{pad/naar/sleutel.pub}}`

- Voeg een SSH-sleutel met een specifieke titel toe aan het account van de momenteel geauthenticeerde gebruiker:

`gh ssh-key add {{[-t|--title]}} {{titel}} {{pad/naar/sleutel.pub}}`

- Toon de help:

`gh ssh-key`
