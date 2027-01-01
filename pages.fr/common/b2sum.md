# b2sum

> Calcule les sommes de contrôle cryptographiques BLAKE2.
> Plus d'informations : <https://www.gnu.org/software/coreutils/manual/html_node/b2sum-invocation.html>.

- Calcule la somme de contrôle BLAKE2 d'un fichier :

`b2sum {{chemin/vers/fichier}}`

- Calcule les sommes de contrôle BLAKE2 pour plusieurs fichiers :

`b2sum {{chemin/vers/fichier1 chemin/vers/fichier2 ...}} >{{chemin/vers/fichier.b2}}`

- Calcule la somme de contrôle BLAKE2 depuis `stdin` :

`{{commande}} | b2sum`

- Lis un fichier contenant des sommes de contrôle BLAKE2 et des noms de fichier et vérifie que tous les fichiers ont des sommes de contrôle correspondantes :

`b2sum {{[-c|--check]}} {{chemin/vers/fichier.b2}}`

- Affiche un message uniquement pour les fichiers manquants ou lorsque la vérification échoue :

`b2sum {{[-c|--check]}} --quiet {{chemin/vers/fichier.b2}}`

- N'affiche un message que pour les fichiers pour lesquels la vérification a échoué, en ignorant les fichiers manquants :

`b2sum --ignore-missing {{[-c|--check]}} --quiet {{chemin/vers/fichier.b2}}`
