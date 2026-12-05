# brew uninstall

> Désinstalle une formule ou un cask Homebrew.
> Utilisez `brew autoremove` ensuite pour supprimer les dépendances inutilisées.
> Plus d'informations : <https://docs.brew.sh/Manpage#uninstall-remove-rm-options-installed_formulainstalled_cask->.

- Désinstalle une formule ou un cask :

`brew {{[rm|uninstall]}} {{formule|cask}}`

- Désinstalle un cask et supprime tous les fichiers associés :

`brew {{[rm|uninstall]}} --zap {{cask}}`
