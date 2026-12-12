# flatpak remotes

> Toon externe repositories die voor Flatpak zijn geconfigureerd.
> Zie ook: `flatpak`, `flatpak-remote-info`.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remotes>.

- Toon geconfigureerde remotes voor zowel gebruikers- als systeeminstallaties:

`flatpak remotes`

- Toon remotes met al hun details:

`flatpak remotes {{[-d|--show-details]}}`

- Toon remotes, inclusief uitgeschakelde:

`flatpak remotes --show-disabled`

- Toon alleen remotes van de installatie van de huidige gebruiker:

`flatpak remotes {{[-u|--user]}}`

- Toon specifieke kolommen met informatie:

`flatpak remotes --columns {{name,url,priority,...}}`

- Toon de beschikbare kolommen:

`flatpak remotes --columns help`
