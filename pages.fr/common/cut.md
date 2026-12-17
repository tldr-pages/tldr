# cut

> Extraire des champs de `stdin` ou de fichiers.
> Plus d'informations : <https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html>.

- Affiche le cinquième caractère de chaque ligne :

`{{commande}} | cut {{[-c|--characters]}} 5`

- Affiche du cinquième au dixième caractère de chaque ligne du fichier spécifié :

`cut {{[-c|--characters]}} 5-10 {{chemin/vers/fichier}}`

- Découpe chaque ligne d'un fichier en champs selon un délimiteur et affiche les champs deux et six (le délimiteur par défaut est `TAB`) :

`cut {{[-f|--fields]}} 2,6 {{chemin/vers/fichier}}`

- Découpe chaque ligne selon le délimiteur spécifié et affiche tous les champs à partir du deuxième :

`{{commande}} | cut {{[-d|--delimiter]}} "{{délimiteur}}" {{[-f|--fields]}} 2-`

- Utilise l'espace comme délimiteur et affiche uniquement les 3 premiers champs :

`{{commande}} | cut {{[-d|--delimiter]}} " " {{[-f|--fields]}} -3`

- Affiche uniquement les lignes qui contiennent le délimiteur :

`{{commande}} | cut {{[-d|--delimiter]}} "{{:}}" {{[-f|--fields]}} {{1}} {{[-s|--only-delimited]}}`

- Affiche des champs spécifiques de lignes qui se terminent par `NUL` au lieu d'un saut de ligne :

`{{find . -print0}} | cut {{[-z|--zero-terminated]}} {{[-d|--delimiter]}} "{{/}}" {{[-f|--fields]}} {{2}}`
