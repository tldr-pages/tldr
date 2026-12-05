# brew leaves

> Liste les formules installées qui ne sont dépendances d'aucune autre formule ou cask installé.
> Plus d'informations : <https://docs.brew.sh/Manpage#leaves---installed-on-request---installed-as-dependency>.

- Liste les formules installées qui ne dépendent d'aucune autre formule ou cask installé :

`brew leaves`

- Liste uniquement les feuilles installées manuellement :

`brew leaves {{[-r|--installed-on-request]}}`

- Liste uniquement les feuilles installées comme dépendances :

`brew leaves {{[-p|--installed-as-dependency]}}`

- Affiche l'aide :

`brew leaves {{[-h|--help]}}`
