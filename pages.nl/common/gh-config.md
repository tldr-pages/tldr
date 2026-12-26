# gh config

> Wijzig de configuratie van de GitHub CLI.
> Meer informatie: <https://cli.github.com/manual/gh_config>.

- Toon welk Git-protocol wordt gebruikt:

`gh config get git_protocol`

- Stel het protocol in op SSH:

`gh config set git_protocol ssh`

- Gebruik `delta` in zij-aan-zij-modus als standaardpager voor alle `gh`-commando's:

`gh config set pager 'delta --side-by-side'`

- Stel de teksteditor in op Vim:

`gh config set editor {{vim}}`

- Zet de teksteditor terug naar de standaard:

`gh config set editor ""`

- Schakel interactieve prompts uit:

`gh config set prompt {{disabled}}`

- Stel een specifieke configuratiewaarde in:

`gh config set {{sleutel}} {{waarde}}`
