# gh copilot

> Werk met GitHub Copilot.
> Opmerking: Dit commando is verouderd, gebruik in plaats daarvan `copilot`.
> Meer informatie: <https://github.com/github/gh-copilot#usage>.

- Stel een commando voor op basis van een beschrijving:

`gh copilot suggest "{{Installeer git}}"`

- Stel een Git-commando voor:

`gh copilot suggest {{[-t|--target]}} git "{{Maak de meest recente lokale commits ongedaan}}"`

- Leg een commando uit:

`gh copilot explain "{{traceroute example.com}}"`

- Genereer shellspecifieke aliassen voor Bash:

`echo 'eval "$(gh copilot alias -- bash)"' >>~/.bashrc`

- Genereer shellspecifieke aliassen voor Zsh:

`echo 'eval "$(gh copilot alias -- zsh)"' >>~/.zshrc`

- Configureer opties:

`gh copilot config`
