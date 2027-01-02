# git daemon

> Een heel eenvoudige server voor Git-repositories.
> Meer informatie: <https://git-scm.com/docs/git-daemon>.

- Start een Git-daemon met een whitelist van mappen:

`git daemon --export-all {{pad/naar/map1 pad/naar/map2 ...}}`

- Start een Git-daemon met een specifieke basismap en sta pullen toe van alle submappen die op Git-repositories lijken:

`git daemon --base-path={{pad/naar/map}} --export-all --reuseaddr`

- Start een Git-daemon voor de opgegeven map, toon logberichten uitgebreid en sta Git-clients toe ernaar te schrijven:

`git daemon {{pad/naar/map}} --enable=receive-pack --informative-errors --verbose`
