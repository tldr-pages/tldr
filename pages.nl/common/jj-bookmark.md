# jj bookmark

> Beheer bookmarks in een `jj`-repository.
> Bij een Git-backend komen bookmarks overeen met Git-branches.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-bookmark>.

- Maak een nieuwe bookmark aan op de opgegeven revisie:

`jj {{[b|bookmark]}} {{[c|create]}} {{[-r|--revision]}} {{revisie}} {{naam}}`

- Toon alle bestaande bookmarks en hun doelen:

`jj {{[b|bookmark]}} {{[l|list]}}`

- Verplaats een bestaande bookmark naar een andere revisie:

`jj {{[b|bookmark]}} {{[m|move]}} {{[-t|--to]}} {{revisie}} {{naam}}`

- Volg de opgegeven externe bookmarks:

`jj {{[b|bookmark]}} {{[t|track]}} {{naam}}@{{remote}}`

- Verwijder een bookmark en geef de verwijdering bij de volgende push door aan de remotes:

`jj {{[b|bookmark]}} {{[d|delete]}} {{naam}}`

- Vergeet een bookmark lokaal, zonder de verwijdering ervan te markeren voor een push:

`jj {{[b|bookmark]}} {{[f|forget]}} {{naam}}`
