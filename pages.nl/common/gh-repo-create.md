# gh repo create

> Maak een nieuwe GitHub-repository aan.
> Opmerking: `--public`, `--private` of `--internal` is vereist wanneer het commando niet interactief wordt uitgevoerd.
> Meer informatie: <https://cli.github.com/manual/gh_repo_create>.

- Maak interactief een nieuwe repository aan:

`gh repo {{[new|create]}}`

- Maak een private repository aan vanuit de huidige map:

`gh repo {{[new|create]}} {{[-s|--source]}} . --private`

- Maak een publieke repository aan vanuit de huidige map:

`gh repo {{[new|create]}} {{[-s|--source]}} . --public`

- Maak een publieke repository aan met een opgegeven naam en beschrijving:

`gh repo {{[new|create]}} {{repo_naam}} {{[-d|--description]}} "{{repo_beschrijving}}" --public`

- Kloon de nieuwe repository lokaal na het aanmaken:

`gh repo {{[new|create]}} {{repo_naam}} {{[-c|--clone]}} {{--public|--private|--internal}}`
