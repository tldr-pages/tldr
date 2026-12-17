# pulumi watch

> Continuously update the resources in a stack whenever the program's files change.
> More information: <https://www.pulumi.com/docs/iac/cli/commands/pulumi_watch/>.

- Watch the current directory and update the stack on every change:

`pulumi watch`

- Watch and update a specific stack:

`pulumi watch {{[-s|--stack]}} {{stack}}`

- Watch only specific paths for changes:

`pulumi watch --path {{path/to/directory}}`

- Refresh the state of the stack's resources before each update:

`pulumi watch {{[-r|--refresh]}}`

- Display help:

`pulumi watch {{[-h|--help]}}`
