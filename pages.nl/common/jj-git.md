# jj git

> Voer Git-gerelateerde commando's uit voor een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git>.

- Maak een nieuwe door Git ondersteunde repository aan:

`jj git init`

- Maak een nieuwe repository aan die gebaseerd is op een kloon van een Git-repository:

`jj git clone {{bron}}`

- Kloon een Git-repository als `jj`-repository, zonder colocatie:

`jj git clone --no-colocate {{bron}}`

- Haal gegevens op van een Git-remote:

`jj git fetch`

- Push alle gevolgde bookmarks naar de Git-remote:

`jj git push`

- Push de opgegeven bookmark naar de Git-remote:

`jj git push {{[-b|--bookmark]}} {{bookmark}}`

- Converteer naar een gecolokeerde Jujutsu/Git-repository:

`jj git colocation enable`

- Toon het pad naar de onderliggende Git-map:

`jj git root`
