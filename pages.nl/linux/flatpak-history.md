# flatpak history

> Toon historische wijzigingen aan Flatpak-installaties op het systeem.
> Zie ook: `journalctl`.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-history>.

- Toon alle Flatpak-geschiedenisitems:

`flatpak history`

- Toon geschiedenisitems voor de huidige gebruiker in plaats van systeembreed:

`flatpak history {{[-u|--user]}}`

- Toon geschiedenisitems vanaf een specifieke datum of tijd:

`flatpak history --since {{tijd}}`

- Toon geschiedenisitems tot een specifieke datum of tijd:

`flatpak history --until {{tijd}}`

- Toon geschiedenisitems met de nieuwste wijzigingen eerst:

`flatpak history --reverse`

- Toon specifieke kolommen met informatie:

`flatpak history --columns {{application,change,time,...}}`
