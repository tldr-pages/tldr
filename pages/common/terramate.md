# terramate

> Code orchestration, observability, and visibility tool for Terraform, OpenTofu, and Terragrunt.
> More information: <https://terramate.io/docs/cli/reference/cmdline/>.

- Create a new stack:

`terramate create {{path/to/stack}}`

- Format Terramate config files:

`terramate fmt`

- List all stacks:

`terramate list`

- List stacks with changed files:

`terramate list {{[-c|--changed]}}`

- Generate code across stacks:

`terramate generate`

- Run a command across all stacks:

`terramate run -- {{command}}`
