# gh release

> Beheer GitHub-releases.
> Meer informatie: <https://cli.github.com/manual/gh_release>.

- Toon releases in een GitHub-repository, beperkt tot 30 items:

`gh release {{[ls|list]}}`

- Toon informatie over een specifieke release:

`gh release view {{tag}}`

- Maak een nieuwe release aan:

`gh release {{[new|create]}} {{tag}}`

- Verwijder een specifieke release:

`gh release delete {{tag}}`

- Download assets van een specifieke release:

`gh release download {{tag}}`

- Upload assets naar een specifieke release:

`gh release upload {{tag}} {{pad/naar/bestand1 pad/naar/bestand2 ...}}`
