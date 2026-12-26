# glab repo

> Werk met GitLab-repositories.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/repo/_index.md>.

- Maak een nieuwe repository aan (als de naam niet is opgegeven, wordt de naam van de huidige map gebruikt):

`glab repo create {{naam}}`

- Kloon een repository:

`glab repo clone {{eigenaar}}/{{repository}}`

- Fork en kloon een repository:

`glab repo fork {{eigenaar}}/{{repository}} {{[-c|--clone]}}`

- Bekijk een repository in de standaardwebbrowser:

`glab repo view {{eigenaar}}/{{repository}} {{[-w|--web]}}`

- Zoek repositories in de GitLab-instantie:

`glab repo search {{[-s|--search]}} {{zoekopdracht}}`
