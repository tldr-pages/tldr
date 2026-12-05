# brew install

> Installe une formule ou un cask Homebrew.
> Plus d'informations : <https://docs.brew.sh/Manpage#install-options-formulacask->.

- Installe une formule ou un cask :

`brew install {{formule|cask}}`

- Compile et installe une formule depuis les sources (les dépendances sont toujours installées depuis les bottles) :

`brew install {{[-s|--build-from-source]}} {{formule}}`

- Simule une installation, en téléchargeant le manifeste et en affichant ce qui serait installé :

`brew install {{[-n|--dry-run]}} {{formule|cask}}`
