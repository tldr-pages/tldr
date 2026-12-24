# git config

> Gestisci le opzioni di configurazione personalizzate dei repository Git.
> Le configurazioni possono essere locali (per il repository corrente) o globali (per l'utente corrente).
> Maggiori informazioni: <https://git-scm.com/docs/git-config>.

- Imposta globalmente il tuo nome o la tua email (informazioni necessarie per committare e incluse in tutti i commit):

`git config --global {{user.name|user.email}} "{{Il tuo nome|email@example.com}}"`

- Elenca le opzioni di configurazione locali, globali o di sistema, mostrando il file in cui sono salvate:

`git config --{{local|global|system}} {{[-l|--list]}} --show-origin`

- Imposta il valore globale di una data opzione di configurazione (in questo caso un alias):

`git config --global {{alias.unstage}} "reset HEAD --"`

- Mostra il valore di una data opzione di configurazione:

`git config {{alias.unstage}}`

- Usa un alias:

`git {{unstage}}`

- Ripristina un'opzione di configurazione globale al suo valore predefinito:

`git config --global --unset {{alias.unstage}}`

- Modifica la configurazione Git locale (`.git/config`) nell'editor predefinito:

`git config {{[-e|--edit]}}`

- Modifica la configurazione Git globale (`~/.gitconfig` di default, o `$XDG_CONFIG_HOME/git/config` se tale file esiste) nell'editor predefinito:

`git config --global {{[-e|--edit]}}`
