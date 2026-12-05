# git clone

> Clona un repository esistente.
> Maggiori informazioni: <https://git-scm.com/docs/git-clone>.

- Clona un repository esistente in una nuova directory (la directory predefinita ha il nome del repository):

`git clone {{posizione_repository_remoto}} {{percorso/della/directory}}`

- Clona un repository esistente insieme ai suoi sottomoduli:

`git clone --recursive {{posizione_repository_remoto}}`

- Clona solo la directory `.git` di un repository esistente:

`git clone {{[-n|--no-checkout]}} {{posizione_repository_remoto}}`

- Clona un repository locale:

`git clone {{[-l|--local]}} {{percorso/del/repository_locale}}`

- Clona in modalità silenziosa:

`git clone {{[-q|--quiet]}} {{posizione_repository_remoto}}`

- Clona un repository esistente scaricando solo i 10 commit più recenti del ramo predefinito (utile per risparmiare tempo):

`git clone --depth 10 {{posizione_repository_remoto}}`

- Clona un repository esistente scaricando solo uno specifico ramo:

`git clone {{[-b|--branch]}} {{nome}} --single-branch {{posizione_repository_remoto}}`

- Clona un repository esistente usando uno specifico comando SSH:

`git clone {{[-c|--config]}} core.sshCommand="{{ssh -i percorso/della/chiave_ssh_privata}}" {{posizione_repository_remoto}}`
