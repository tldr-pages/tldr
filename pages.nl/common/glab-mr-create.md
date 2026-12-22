# glab mr create

> Beheer GitLab merge requests.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/mr/create.md>.

- Maak interactief een merge request aan:

`glab mr create`

- Maak een merge request aan, waarbij titel en beschrijving uit de commitberichten van de huidige branch worden bepaald:

`glab mr create {{[-f|--fill]}}`

- Maak een concept-merge request aan:

`glab mr create --draft`

- Maak een merge request aan met doelbranch, titel en beschrijving:

`glab mr create {{[-b|--target-branch]}} {{target_branch}} {{[-t|--title]}} "{{titel}}" {{[-d|--description]}} "{{beschrijving}}"`

- Begin met het aanmaken van een merge request in de standaardwebbrowser:

`glab mr create {{[-w|--web]}}`
