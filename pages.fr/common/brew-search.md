# brew search

> Recherche des casks et des formules.
> Plus d'informations : <https://docs.brew.sh/Manpage#search--s-options-textregex->.

- Recherche des casks et des formules à l'aide d'un mot-clé :

`brew search {{mot_clé}}`

- Recherche des casks et des formules à l'aide d'une expression rationnelle (`regex`) :

`brew search /{{regex}}/`

- Active la recherche dans les descriptions :

`brew search --desc {{mot_clé}}`

- Recherche uniquement des formules :

`brew search --formula {{mot_clé}}`

- Recherche uniquement des casks :

`brew search --cask {{mot_clé}}`
