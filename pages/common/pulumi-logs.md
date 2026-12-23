# pulumi logs

> Show aggregated resource logs for a stack.
> More information: <https://www.pulumi.com/docs/iac/cli/commands/pulumi_logs/>.

- Show logs for the current stack:

`pulumi logs`

- Show logs for a specific stack:

`pulumi logs {{[-s|--stack]}} {{stack}}`

- Stream logs continuously as they are emitted:

`pulumi logs {{[-f|--follow]}}`

- Show logs from a given time span (e.g. the last hour):

`pulumi logs --since {{1h}}`

- Show logs for a specific resource only:

`pulumi logs {{[-r|--resource]}} {{resource_name}}`

- Output logs in JSON format:

`pulumi logs --json`

- Display help:

`pulumi logs {{[-h|--help]}}`
