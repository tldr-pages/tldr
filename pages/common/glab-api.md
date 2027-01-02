# glab api

> Make an authenticated HTTP request to the GitLab API and print the response.
> The endpoint is a path of a GitLab API v4 endpoint, or `graphql` for the GraphQL API.
> More information: <https://gitlab.com/gitlab-org/cli/-/tree/main/docs/source/api>.

- List releases for the current project:

`glab api projects/:fullpath/releases`

- List issues for a project by its URL-encoded path:

`glab api projects/{{group}}%2F{{project}}/issues`

- Fetch all pages of issues:

`glab api issues --paginate`

- Print the username of the authenticated user:

`glab api user --jq .username`

- Send a request using a custom HTTP method with a field:

`glab api {{[-X|--method]}} {{POST}} {{endpoint}} {{[-F|--field]}} {{key}}={{value}}`

- Run a GraphQL query:

`glab api graphql {{[-f|--raw-field]}} query='{{query { currentUser { username } }}}'`

- Include the HTTP response headers in the output:

`glab api {{[-i|--include]}} {{endpoint}}`

- Display help:

`glab api --help`
