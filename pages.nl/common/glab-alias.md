# glab alias

> Beheer aliassen van GitLab CLI-commando's.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/alias/_index.md>.

- Toon alle aliassen die `glab` gebruikt:

`glab alias list`

- Maak een alias voor een `glab`-subcommando aan:

`glab alias set {{mrv}} '{{mr view}}'`

- Stel een shell-commando in als `glab`-subcommando:

`glab alias set {{[-s|--shell]}} {{alias_naam}} {{commando}}`

- Verwijder een commandosnelkoppeling:

`glab alias delete {{alias_naam}}`

- Toon de help van het subcommando:

`glab alias`
