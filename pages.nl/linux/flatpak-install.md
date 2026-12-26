# flatpak install

> Installeer flatpak-applicaties en -runtimes.
> Zie ook: `flatpak`, `flatpak update`, `flatpak run`.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-install>.

- Installeer een applicatie vanaf een externe bron:

`flatpak install {{remotenaam}} {{com.example.app}}`

- Installeer een applicatie alleen voor de huidige gebruiker:

`flatpak install {{[-u|--user]}} {{remotenaam}} {{com.example.app}}`

- Installeer een specifieke branch van een applicatie:

`flatpak install {{remotenaam}} {{com.example.app}}//{{branch}}`

- Installeer een applicatie vanuit een `.flatpakref`-bestand of URL:

`flatpak install --from {{pad/naar/bestand.flatpakref|https://voorbeeld.nl/bestand.flatpakref}}`

- Installeer een applicatie vanuit een `.flatpak`-bundelbestand:

`flatpak install --bundle {{pad/naar/bestand.flatpak}}`

- Installeer een applicatie die al is geïnstalleerd opnieuw:

`flatpak install --reinstall {{remotenaam}} {{com.example.app}}`

- Werk een applicatie bij in plaats van te waarschuwen als deze al is geïnstalleerd:

`flatpak install --or-update {{remotenaam}} {{com.example.app}}`

- Installeer een applicatie zonder om bevestiging te vragen:

`flatpak install {{[-y|--assumeyes]}} {{remotenaam}} {{com.example.app}}`
