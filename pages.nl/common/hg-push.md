# hg push

> Push wijzigingen van de lokale repository naar een opgegeven bestemming.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/push>.

- Push wijzigingen naar het "default"-remotepad:

`hg push`

- Push wijzigingen naar een opgegeven externe repository:

`hg push {{pad/naar/doel_repository}}`

- Push een nieuwe branch als deze nog niet bestaat (standaard uitgeschakeld):

`hg push --new-branch`

- Geef een specifieke revisie-changeset op om te pushen:

`hg push {{[-r|--rev]}} {{revisie}}`

- Geef een specifieke branch op om te pushen:

`hg push {{[-b|--branch]}} {{branch}}`

- Geef een specifieke bookmark op om te pushen:

`hg push {{[-B|--bookmark]}} {{bookmark}}`
