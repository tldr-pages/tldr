# glab mr

> Beheer GitLab merge requests.
> Sommige subcommando's, zoals `create`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/mr/_index.md>.

- Maak een merge request aan:

`glab mr create`

- Check een specifieke merge request lokaal uit:

`glab {{[co|mr checkout]}} {{mr_nummer}}`

- Check een merge request van een specifieke repository uit:

`glab {{[co|mr checkout]}} {{mr_nummer}} {{[-R|--repo]}} {{repo_eigenaar}}/{{repository}}`

- Bekijk de wijzigingen in de merge request:

`glab mr diff`

- Keur de merge request voor de huidige branch goed:

`glab mr approve`

- Voeg de merge request van de huidige branch interactief samen:

`glab mr merge`

- Bewerk een merge request interactief:

`glab mr update`

- Bewerk de doelbranch van een merge request:

`glab mr update --target-branch {{branch_naam}}`
