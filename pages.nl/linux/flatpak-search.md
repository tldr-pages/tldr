# flatpak search

> Zoek naar Flatpak-applicaties en -runtimes in geconfigureerde remotes.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-search>.

- Zoek naar een applicatie of runtime:

`flatpak search "{{tekst}}"`

- Doorzoek alleen de remotes van de huidige gebruiker:

`flatpak search {{[-u|--user]}} "{{tekst}}"`

- Toon specifieke kolommen voor elk resultaat:

`flatpak search --columns {{name,application,version,...}} "{{tekst}}"`
