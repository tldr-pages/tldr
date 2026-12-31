# gh auth

> Authenticeer bij een GitHub-host.
> Meer informatie: <https://cli.github.com/manual/gh_auth>.

- Log in met een interactieve prompt:

`gh auth login`

- Log in met een token van `stdin` (aan te maken op <https://github.com/settings/tokens>):

`echo {{jouw_token}} | gh auth login --with-token`

- Controleer of je bent ingelogd:

`gh auth status`

- Log uit:

`gh auth logout`

- Log in bij een specifieke GitHub Enterprise Server:

`gh auth login {{[-h|--hostname]}} {{github.example.com}}`

- Vernieuw de opgeslagen inloggegevens en behoud eerder toegevoegde scopes:

`gh auth refresh`

- Breid de machtigingsscopes uit:

`gh auth refresh {{[-s|--scopes]}} {{repo,admin:repo_hook,admin:org,admin:public_key,admin:org_hook,...}}`
