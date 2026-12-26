# flatpak

> Bouw, installeer en voer flatpak-applicaties en -runtimes uit.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak>.

- Voer een geïnstalleerde applicatie uit:

`flatpak run {{com.example.app}}`

- Installeer een applicatie vanaf een externe bron:

`flatpak install {{remotenaam}} {{com.example.app}}`

- Toon geïnstalleerde applicaties, zonder runtimes:

`flatpak list --app`

- Werk alle geïnstalleerde applicaties en runtimes bij:

`flatpak update`

- Voeg een externe bron toe:

`flatpak remote-add --if-not-exists {{remotenaam}} {{remote_url}}`

- Verwijder een geïnstalleerde applicatie:

`flatpak remove {{com.example.app}}`

- Verwijder alle ongebruikte applicaties:

`flatpak remove --unused`

- Toon informatie over een geïnstalleerde applicatie:

`flatpak info {{com.example.app}}`
