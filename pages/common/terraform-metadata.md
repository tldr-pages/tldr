# terraform metadata

> Show metadata about Terraform.
> More information: <https://developer.hashicorp.com/terraform/internals/functions-meta>.

- Output the signatures and descriptions of all available functions in JSON format:

`terraform metadata functions -json`

- List the names of all available functions:

`terraform metadata functions -json | jq '.function_signatures | keys'`

- Show the signature and description of a specific function:

`terraform metadata functions -json | jq '.function_signatures.{{function_name}}'`
