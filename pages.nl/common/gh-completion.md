# gh completion

> Genereer shell-completionscripts voor GitHub CLI-commando's.
> Meer informatie: <https://cli.github.com/manual/gh_completion>.

- Toon een completionscript:

`gh completion {{[-s|--shell]}} {{bash|zsh|fish|powershell}}`

- Voeg het `gh`-completionscript toe aan `~/.bashrc`:

`gh completion {{[-s|--shell]}} bash >>~/.bashrc`

- Voeg het `gh`-completionscript toe aan `~/.zshrc`:

`gh completion {{[-s|--shell]}} zsh >>~/.zshrc`

- Toon de help van het subcommando:

`gh completion`
