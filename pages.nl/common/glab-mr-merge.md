# glab mr merge

> Voeg GitLab merge requests samen.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/mr/merge.md>.

- Voeg de merge request van de huidige branch interactief samen:

`glab mr merge`

- Voeg de opgegeven merge request interactief samen:

`glab mr merge {{mr_nummer}}`

- Voeg de merge request samen en verwijder de branch lokaal en op de remote:

`glab mr merge {{[-d|--remove-source-branch]}}`

- Squash de huidige merge request tot één commit met de berichttekst en voeg samen:

`glab mr merge {{[-s|--squash]}} {{[-m|--message]}} "{{commitbericht}}"`

- Toon de help:

`glab mr merge --help`
