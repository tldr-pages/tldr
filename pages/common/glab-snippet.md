# glab snippet

> Create GitLab snippets.
> More information: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/snippet/_index.md>.

- Create a new project snippet from a file:

`glab snippet create {{path/to/file}} {{[-t|--title]}} "{{title}}"`

- Create a new personal snippet:

`glab snippet create {{[-p|--personal]}} {{path/to/file}} {{[-t|--title]}} "{{title}}"`

- Create a snippet with a description:

`glab snippet create {{path/to/file}} {{[-t|--title]}} "{{title}}" {{[-d|--description]}} "{{description}}"`

- Create a snippet with a specific visibility level:

`glab snippet create {{path/to/file}} {{[-t|--title]}} "{{title}}" {{[-v|--visibility]}} {{public|internal|private}}`

- Create a snippet from `stdin`:

`echo "{{code}}" | glab snippet create {{[-t|--title]}} "{{title}}" {{[-f|--filename]}} "{{filename}}"`

- Create a snippet for a specific repository:

`glab snippet create {{[-R|--repo]}} {{owner}}/{{repository}} {{path/to/file}} {{[-t|--title]}} "{{title}}"`
