# git remote

> Beheer de set gevolgde repositories ("remotes").
> Meer informatie: <https://git-scm.com/docs/git-remote>.

- Toon bestaande remotes met hun namen en URL's:

`git remote {{[-v|--verbose]}}`

- Toon informatie over een remote:

`git remote show {{externe_naam}}`

- Voeg een remote toe:

`git remote add {{externe_naam}} {{externe_url}}`

- Wijzig de URL van een remote (gebruik `--add` om de bestaande URL te behouden):

`git remote set-url {{externe_naam}} {{nieuwe_url}}`

- Stel de push-remote in op een andere dan de fetch-remote:

`git remote set-url {{externe_naam}} {{nieuwe_url}} --push`

- Toon de URL van een remote:

`git remote get-url {{externe_naam}}`

- Verwijder een remote:

`git remote remove {{externe_naam}}`

- Hernoem een remote:

`git remote rename {{oude_naam}} {{nieuwe_naam}}`
