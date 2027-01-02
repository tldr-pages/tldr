# git fetch

> Haal objecten en refs op van een externe repository.
> Meer informatie: <https://git-scm.com/docs/git-fetch>.

- Haal de laatste wijzigingen op van de standaard externe upstream-repository (indien ingesteld):

`git fetch`

- Haal nieuwe branches op van een specifieke externe upstream-repository:

`git fetch {{externe_naam}}`

- Haal de laatste wijzigingen op van alle externe upstream-repositories:

`git fetch --all`

- Haal ook tags op van de externe upstream-repository:

`git fetch {{[-t|--tags]}}`

- Verwijder lokale referenties naar externe branches die upstream zijn verwijderd:

`git fetch {{[-p|--prune]}}`

- Verdiep de huidige shallow branch met 2 commits:

`git fetch --deepen 2`

- Werk de `main`-branch bij zonder ernaar te wisselen (gelijkwaardig aan `git pull`):

`git fetch {{origin}} main:main`
