# hg pull

> Haal wijzigingen van een opgegeven repository op naar de lokale repository.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/pull>.

- Haal op van het "default"-bronpad:

`hg pull`

- Haal op van een opgegeven bronrepository:

`hg pull {{pad/naar/bron_repository}}`

- Werk de lokale repository bij naar de kop van de remote:

`hg pull {{[-u|--update]}}`

- Haal wijzigingen op, ook als de externe repository niet gerelateerd is:

`hg pull {{[-f|--force]}}`

- Geef een specifieke revisie-changeset op om tot en met op te halen:

`hg pull {{[-r|--rev]}} {{revisie}}`

- Geef een specifieke branch op om op te halen:

`hg pull {{[-b|--branch]}} {{branch}}`

- Geef een specifieke bookmark op om op te halen:

`hg pull {{[-B|--bookmark]}} {{bookmark}}`
