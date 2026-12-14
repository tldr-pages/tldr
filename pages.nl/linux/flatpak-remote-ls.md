# flatpak remote-ls

> Toon de applicaties en runtimes die beschikbaar zijn in een externe repository.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-ls>.

- Toon alle applicaties en runtimes die in alle remotes beschikbaar zijn:

`flatpak remote-ls`

- Toon alle applicaties en runtimes die in een specifieke remote beschikbaar zijn:

`flatpak remote-ls {{remotenaam}}`

- Toon alleen applicaties in een specifieke remote:

`flatpak remote-ls --app {{remotenaam}}`

- Toon alleen runtimes in een specifieke remote:

`flatpak remote-ls --runtime {{remotenaam}}`

- Toon alleen applicaties en runtimes waarvoor updates beschikbaar zijn:

`flatpak remote-ls --updates`

- Toon alles, inclusief locale- en debug-extensies:

`flatpak remote-ls {{[-a|--all]}} {{remotenaam}}`

- Toon details zoals architecturen, branches en commit-ID's:

`flatpak remote-ls {{[-d|--show-details]}} {{remotenaam}}`
