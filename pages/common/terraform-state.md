# terraform state

> Perform advanced state management in Terraform.
> More information: <https://developer.hashicorp.com/terraform/cli/commands/state>.

- List all resources in the state:

`terraform state list`

- Show the attributes of a single resource in the state:

`terraform state show {{resource_type.resource_name}}`

- Move a resource to a new address:

`terraform state mv {{source_resource}} {{destination_resource}}`

- Remove a resource from the state without destroying the real infrastructure:

`terraform state rm {{resource_type.resource_name}}`

- Pull the current state and output it to `stdout`:

`terraform state pull`

- Upload a local state file to the configured backend:

`terraform state push {{path/to/terraform.tfstate}}`
