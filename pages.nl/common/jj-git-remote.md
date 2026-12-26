# jj git remote

> Beheer Git-remotes.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git-remote>.

- Toon alle Git-remotes:

`jj git remote list`

- Voeg een Git-remote toe:

`jj git remote add {{remote_naam}} {{remote_url}}`

- Voeg een Git-remote toe met een specifieke push-URL:

`jj git remote add --push-url {{push_url}} {{remote_naam}} {{remote_url}}`

- Wijzig de URL van een Git-remote:

`jj git remote set-url {{remote_naam}} {{remote_url}}`

- Stel de push-URL van een Git-remote in:

`jj git remote set-url --push {{push_url}} {{remote_naam}}`

- Stel zowel de fetch- als de push-URL van een Git-remote in:

`jj git remote set-url --fetch {{fetch_url}} --push {{push_url}} {{remote_naam}}`

- Verwijder een Git-remote:

`jj git remote remove {{remote_naam}}`

- Hernoem een Git-remote:

`jj git remote rename {{oude_naam}} {{nieuwe_naam}}`
