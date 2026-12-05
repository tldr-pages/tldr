# brew tap

> Ajoute un dépôt de formules Homebrew. Sans argument, liste tous les taps Homebrew installés.
> Plus d'informations : <https://docs.brew.sh/Manpage#tap-options-userrepo-url>.

- Liste les taps Homebrew installés :

`brew tap`

- Ajoute un dépôt Git hébergé sur GitHub :

`brew tap {{nom_utilisateur_github}}/{{nom_dépôt_github}}`

- Ajoute un dépôt Git hébergé en dehors de GitHub :

`brew tap {{nom_utilisateur}}/{{nom_dépôt}} {{url_clone_git}}`

- Ajoute un dépôt hébergé sur GitLab :

`brew tap {{nom_utilisateur}}/{{nom_dépôt}} https://gitlab.com/{{nom_utilisateur}}/{{nom_dépôt}}.git`

- Affiche l'aide :

`brew tap {{[-h|--help]}}`
