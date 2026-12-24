# glab auth

> Authenticeer bij een GitLab-host.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/auth/_index.md>.

- Log interactief in:

`glab auth login`

- Log in met een token:

`glab auth login {{[-t|--token]}} {{token}}`

- Controleer de authenticatiestatus:

`glab auth status`

- Log in bij een specifieke GitLab-instantie:

`glab auth login {{[-h|--hostname]}} {{gitlab.example.com}}`
