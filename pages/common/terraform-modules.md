# terraform modules

> List the modules declared in a Terraform configuration and their resolved versions.
> More information: <https://developer.hashicorp.com/terraform/cli/commands/modules>.

- List all modules declared in the current configuration:

`terraform modules`

- Output the modules in JSON format:

`terraform modules -json`

- Specify values for input variables of the root module:

`terraform modules -var '{{name1}}={{value1}}' -var '{{name2}}={{value2}}'`

- Specify values for input variables from a file:

`terraform modules -var-file {{path/to/file.tfvars}}`
