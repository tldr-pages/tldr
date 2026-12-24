# kubectl completion

> Genereer shell-completioncode voor `kubectl`-commando's.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_completion/>.

- Toon het completionscript voor Bash, Zsh, fish of PowerShell:

`kubectl completion {{bash|zsh|fish|powershell}}`

- Laad Bash- of Zsh-completions in de huidige shellsessie:

`source <(kubectl completion {{bash|zsh}})`

- Voeg het Bash-completionscript toe aan `~/.bashrc`:

`kubectl completion bash >>~/.bashrc`

- Schrijf het Zsh-completionscript naar een bestand in het `fpath`:

`kubectl completion zsh >"${fpath[1]}/_kubectl"`

- Laad fish-completions in de huidige shellsessie:

`kubectl completion fish | source`

- Maak fish-completions permanent:

`kubectl completion fish >~/.config/fish/completions/kubectl.fish`

- Laad PowerShell-completions in de huidige shellsessie:

`kubectl completion powershell | Out-String | Invoke-Expression`

- Maak PowerShell-completions permanent:

`kubectl completion powershell >>$PROFILE`
