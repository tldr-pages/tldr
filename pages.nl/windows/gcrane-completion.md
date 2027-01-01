# gcrane completion

> Genereer het autocompletionscript voor gcrane voor de opgegeven shell.
> De beschikbare shells zijn Bash, fish, PowerShell en Zsh.
> Meer informatie: <https://github.com/google/go-containerregistry/blob/main/cmd/gcrane/README.md>.

- Genereer het autocompletionscript voor je shell:

`gcrane completion {{shell_naam}}`

- Zet de completionbeschrijvingen uit:

`gcrane completion {{shell_naam}} --no-descriptions`

- Laad completions in je huidige shellsessie (PowerShell):

`gcrane completion powershell | Out-String | Invoke-Expression`

- Toon de help:

`gcrane completion {{shell_naam}} {{[-h|--help]}}`
