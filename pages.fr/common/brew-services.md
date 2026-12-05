# brew services

> Gère les services d'arrière-plan avec `launchctl` sur macOS ou `systemctl` sur Linux.
> Plus d'informations : <https://docs.brew.sh/Manpage#services-subcommand>.

- Liste tous les services gérés pour l'utilisateur actuel :

`brew services`

- Affiche plus d'informations sur tous les services gérés :

`brew services info --all`

- Démarre un service immédiatement et l'enregistre pour démarrer à la connexion (ou au démarrage) :

`brew services start {{formule}}`

- Arrête le service immédiatement et le supprime du démarrage à la connexion (ou au démarrage) :

`brew services stop {{formule}}`

- Arrête (si nécessaire) et démarre le service immédiatement et l'enregistre pour démarrer à la connexion (ou au démarrage) :

`brew services restart {{formule}}`

- Supprime tous les services inutilisés :

`brew services cleanup`
