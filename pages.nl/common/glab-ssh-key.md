# glab ssh-key

> Beheer SSH-sleutels voor een GitLab-account.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/ssh-key/_index.md>.

- Toon SSH-sleutels van de momenteel geauthenticeerde gebruiker:

`glab ssh-key list`

- Toon SSH-sleutels inclusief hun numerieke ID's:

`glab ssh-key list --show-id`

- Voeg een SSH-sleutel toe vanuit een publiek sleutelbestand met een titel:

`glab ssh-key add {{pad/naar/sleutel.pub}} {{[-t|--title]}} "{{titel}}"`

- Voeg een SSH-sleutel toe vanuit `stdin` met een titel:

`glab ssh-key add {{[-t|--title]}} "{{titel}}"`

- Voeg een SSH-sleutel toe met een specifiek gebruikstype (standaard `auth_and_signing`):

`glab ssh-key add {{pad/naar/sleutel.pub}} {{[-t|--title]}} "{{titel}}" {{[-u|--usage-type]}} {{auth|signing|auth_and_signing}}`

- Voeg een SSH-sleutel toe met een vervaldatum (ISO 8601-formaat):

`glab ssh-key add {{pad/naar/sleutel.pub}} {{[-t|--title]}} "{{titel}}" {{[-e|--expires-at]}} "{{YYYY-MM-DD}}"`

- Bekijk details van een specifieke SSH-sleutel via het numerieke ID:

`glab ssh-key get {{sleutel_id}}`

- Verwijder een SSH-sleutel uit het account van de geauthenticeerde gebruiker via het numerieke ID:

`glab ssh-key delete {{sleutel_id}}`
