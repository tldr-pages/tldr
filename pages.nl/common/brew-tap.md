# brew tap

> Voeg een Homebrew-formula-repository toe (tap). Zonder argumenten worden alle geïnstalleerde Homebrew-taps getoond.
> Meer informatie: <https://docs.brew.sh/Manpage#tap-options-userrepo-url>.

- Toon geïnstalleerde Homebrew-taps:

`brew tap`

- Tap een Git-repository die op GitHub wordt gehost:

`brew tap {{github_gebruikersnaam}}/{{github_repositorynaam}}`

- Tap een Git-repository die buiten GitHub wordt gehost:

`brew tap {{gebruikersnaam}}/{{repositorynaam}} {{git_kloon_url}}`

- Tap een repository die op GitLab wordt gehost:

`brew tap {{gebruikersnaam}}/{{repositorynaam}} https://gitlab.com/{{gebruikersnaam}}/{{repositorynaam}}.git`

- Toon de help:

`brew tap {{[-h|--help]}}`
