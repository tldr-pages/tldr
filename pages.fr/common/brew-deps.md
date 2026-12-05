# brew deps

> Affiche les dépendances des formules et des casks.
> Voir aussi : `brew leaves`.
> Plus d'informations : <https://docs.brew.sh/Manpage#deps-options-formulacask->.

- Affiche les dépendances d'une formule :

`brew deps {{formule}}`

- Affiche uniquement les dépendances déclarées directement dans une formule :

`brew deps {{[-1|--direct]}} {{formule}}`

- Affiche les dépendances d'une formule sous forme d'arborescence :

`brew deps --tree {{formule}}`

- Affiche les dépendances partagées par plusieurs formules :

`brew deps {{formule1 formule2 ...}}`

- Affiche les dépendances d'au moins une des formules indiquées :

`brew deps --union {{formule1 formule2 ...}}`

- Inclut les dépendances de compilation et les marque dans la sortie :

`brew deps --include-build --annotate {{formule}}`

- Affiche les dépendances de toutes les formules installées :

`brew deps --installed`

- Affiche l'aide :

`brew deps {{[-h|--help]}}`
