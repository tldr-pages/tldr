# brew

> Homebrew - een pakketbeheerder voor macOS en Linux.
> Sommige subcommando's, zoals `install`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.brew.sh/Manpage>.

- Installeer de nieuwste stabiele versie van een formula of cask:

`brew install {{formula|cask}}`

- Toon alle geïnstalleerde formulae en casks:

`brew list`

- Upgrade een geïnstalleerde formula of cask (zonder opgave worden alle geïnstalleerde formulae/casks geüpgraded):

`brew upgrade {{formula|cask}}`

- Haal de nieuwste versie van Homebrew en van alle formulae en casks op uit de Homebrew-bronrepository:

`brew update`

- Toon formulae en casks waarvan een nieuwere versie beschikbaar is:

`brew outdated`

- Zoek naar beschikbare formulae (d.w.z. pakketten) en casks (d.w.z. native macOS `.app`-pakketten):

`brew search {{tekst}}`

- Toon informatie over een formula of cask (versie, installatiepad, afhankelijkheden, enz.):

`brew info {{formula|cask}}`

- Controleer de lokale Homebrew-installatie op mogelijke problemen:

`brew doctor`
