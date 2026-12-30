# glab api

> Make an authenticated request to the GitLab API.
> More information: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/api/_index.md>.

- List the releases of the current project:

`glab api projects/:fullpath/releases`

- List the issues of a specific project:

`glab api projects/{{owner}}/{{project}}/issues`

- Print the username of the authenticated user:

`glab api user --jq {{.username}}`

- Fetch all pages of issues:

`glab api issues --paginate`

- Run a GraphQL query:

`glab api graphql -f query="{{query { currentUser { username } }}"`

- Upload a file to a project wiki:

`glab api --method POST projects/:fullpath/wikis/attachments --form "{{file=@./image.png}}" --form "{{branch=main}}"`
