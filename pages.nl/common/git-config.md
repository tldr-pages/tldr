# git config

> Beheer aangepaste configuratie-opties voor Git-repositories.
> Deze configuraties kunnen lokaal (voor de huidige repository) of globaal (voor de huidige gebruiker) zijn.
> Meer informatie: <https://git-scm.com/docs/git-config>.

- Stel globaal je naam of e-mailadres in (deze informatie is vereist om te committen naar een repository en wordt in alle commits opgenomen):

`git config --global {{user.name|user.email}} "{{Jouw naam|e-mail@voorbeeld.nl}}"`

- Toon lokale, globale of systeemconfiguratie-items en toon hun bestandslocatie:

`git config --{{local|global|system}} {{[-l|--list]}} --show-origin`

- Stel de globale waarde van een bepaald configuratie-item in (in dit geval een alias):

`git config --global {{alias.unstage}} "reset HEAD --"`

- Haal de waarde van een bepaald configuratie-item op:

`git config {{alias.unstage}}`

- Gebruik een alias:

`git {{unstage}}`

- Zet een globaal configuratie-item terug naar de standaardwaarde:

`git config --global --unset {{alias.unstage}}`

- Bewerk de lokale Git-configuratie (`.git/config`) in de standaardeditor:

`git config {{[-e|--edit]}}`

- Bewerk de globale Git-configuratie (standaard `~/.gitconfig`, of `$XDG_CONFIG_HOME/git/config` als dat bestand bestaat) in de standaardeditor:

`git config --global {{[-e|--edit]}}`
