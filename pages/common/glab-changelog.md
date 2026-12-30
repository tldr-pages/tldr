# glab changelog

> Generate changelogs from a project's commit history.
> More information: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/changelog/_index.md>.

- Generate a changelog for the version detected by `git describe`:

`glab changelog generate`

- Generate a changelog for a specific version:

`glab changelog generate --version {{1.2.0}}`

- Generate a changelog for commits between two SHAs:

`glab changelog generate --from {{abc123}} --to {{def456}}`

- Generate a changelog using a custom changelog configuration file:

`glab changelog generate --config-file {{path/to/config.yml}}`

- Generate a changelog with a specific release date:

`glab changelog generate --date {{2016-03-11T03:45:40Z}}`
