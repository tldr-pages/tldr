# brew install

> Installeer een Homebrew-formula of -cask.
> Meer informatie: <https://docs.brew.sh/Manpage#install-options-formulacask->.

- Installeer een formula/cask:

`brew install {{formula|cask}}`

- Bouw en installeer een formula vanuit de broncode (afhankelijkheden worden nog steeds uit bottles geïnstalleerd):

`brew install {{[-s|--build-from-source]}} {{formula}}`

- Simuleer een installatie, download het manifest en toon wat er geïnstalleerd zou worden:

`brew install {{[-n|--dry-run]}} {{formula|cask}}`
