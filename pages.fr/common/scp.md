# scp

> Copie sécurisée.
> Copie des fichiers entre des hôtes en utilisant Secure Copy Protocol via SSH.
> Plus d'informations : <https://man.openbsd.org/scp>.

- Copie un fichier local vers un hôte distant :

`scp {{chemin/vers/fichier_local}} {{hôte_distant}}:{{chemin/vers/fichier_distant}}`

- Utilise un port spécifique pour se connecter à l'hôte distant :

`scp -P {{port}} {{chemin/vers/fichier_local}} {{hôte_distant}}:{{chemin/vers/fichier_distant}}`

- Copie un fichier d'un hôte distant vers un répertoire local :

`scp {{hôte_distant}}:{{chemin/vers/fichier_distant}} {{chemin/vers/répertoire_local}}`

- Copie récursivement le contenu d'un répertoire d'un hôte distant vers un répertoire local :

`scp -r {{hôte_distant}}:{{chemin/vers/répertoire_distant}} {{chemin/vers/répertoire_local}}`

- Copie un fichier entre deux hôtes distants en passant par l'hôte local :

`scp -3 {{hôte1}}:{{chemin/vers/fichier_distant}} {{hôte2}}:{{chemin/vers/répertoire_distant}}`

- Utilise un nom d'utilisateur spécifique pour se connecter à l'hôte distant :

`scp {{chemin/vers/fichier_local}} {{nom_d_utilisateur_distant}}@{{hôte_distant}}:{{chemin/vers/répertoire_distant}}`

- Utilise une clé privée SSH spécifique pour s'authentifier auprès de l'hôte distant :

`scp -i {{~/.ssh/clé_privée}} {{chemin/vers/fichier_local}} {{hôte_distant}}:{{chemin/vers/fichier_distant}}`

- Utilise un proxy spécifique pour se connecter à l'hôte distant :

`scp -J {{nom_d_utilisateur_proxy}}@{{hôte_proxy}} {{chemin/vers/fichier_local}} {{hôte_distant}}:{{chemin/vers/fichier_distant}}`
