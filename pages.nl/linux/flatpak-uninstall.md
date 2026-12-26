# flatpak uninstall

> Verwijder flatpak-applicaties en -runtimes.
> Zie ook: `flatpak install`, `flatpak update`.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-uninstall>.

- Verwijder een applicatie of runtime:

`flatpak uninstall {{com.example.app}}`

- Verwijder een applicatie uit de installatie per gebruiker:

`flatpak uninstall {{[-u|--user]}} {{com.example.app}}`

- Verwijder een applicatie en wis de bijbehorende gegevens in `~/.var/app`:

`flatpak uninstall --delete-data {{com.example.app}}`

- Verwijder alle ongebruikte applicaties en runtimes:

`flatpak uninstall --unused`

- Wis de gegevens van alle applicaties die niet meer zijn geïnstalleerd:

`flatpak uninstall --delete-data`

- Verwijder een applicatie zonder om bevestiging te vragen:

`flatpak uninstall {{[-y|--assumeyes]}} {{com.example.app}}`

- Verwijder alle applicaties en runtimes:

`flatpak uninstall --all`
