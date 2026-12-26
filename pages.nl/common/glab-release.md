# glab release

> Beheer GitLab-releases.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/release/_index.md>.

- Toon releases in een GitLab-repository (beperkt tot 30 items):

`glab release list`

- Toon informatie over een specifieke release:

`glab release view {{tag}}`

- Maak een nieuwe release aan:

`glab release create {{tag}}`

- Verwijder een specifieke release:

`glab release delete {{tag}}`

- Download assets van een specifieke release:

`glab release download {{tag}}`

- Upload assets naar een specifieke release:

`glab release upload {{tag}} {{pad/naar/bestand1 pad/naar/bestand2 ...}}`
