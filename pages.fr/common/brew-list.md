# brew list

> Liste les formules/casks installés ou leurs fichiers.
> Plus d'informations : <https://docs.brew.sh/Manpage#list-ls-options-installed_formulainstalled_cask->.

- Liste toutes les formules et tous les casks installés :

`brew {{[ls|list]}}`

- Liste les fichiers appartenant à une formule installée :

`brew {{[ls|list]}} {{formule}}`

- Liste les artefacts d'un cask :

`brew {{[ls|list]}} {{cask}}`

- Liste uniquement les formules :

`brew {{[ls|list]}} --formula`

- Liste uniquement les casks :

`brew {{[ls|list]}} --cask`

- Liste uniquement les formules épinglées :

`brew {{[ls|list]}} --pinned`
