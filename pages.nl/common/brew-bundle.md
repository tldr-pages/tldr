# brew bundle

> Bundler voor Homebrew, Homebrew Cask en de Mac App Store.
> Meer informatie: <https://docs.brew.sh/Manpage#bundle-subcommand>.

- Installeer pakketten uit een Brewfile in het huidige pad:

`brew bundle`

- Installeer pakketten uit een specifieke Brewfile op een specifiek pad:

`brew bundle --file {{pad/naar/bestand}}`

- Maak een Brewfile van alle geïnstalleerde pakketten:

`brew bundle dump`

- Verwijder alle formulae die niet in de Brewfile staan:

`brew bundle cleanup --force`

- Controleer of er iets te installeren of upgraden valt in de Brewfile:

`brew bundle check`

- Toon alle items in de Brewfile:

`brew bundle list --all`
