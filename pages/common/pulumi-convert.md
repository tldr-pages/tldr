# pulumi convert

> Convert a Pulumi program to another language or from another infrastructure as code format.
> More information: <https://www.pulumi.com/docs/iac/cli/commands/pulumi_convert/>.

- Convert the Pulumi program in the current directory to a given language:

`pulumi convert --language {{typescript|python|go|csharp|java|yaml}}`

- Convert a program from another source format (e.g. Terraform) to a given language:

`pulumi convert --from {{terraform}} --language {{typescript|python|go|csharp|java|yaml}}`

- Convert a program and write the output to a specific directory:

`pulumi convert --language {{language}} --out {{path/to/directory}}`

- Convert a program and give the generated project a specific name:

`pulumi convert --language {{language}} --name {{project_name}}`

- Convert a program without installing dependencies or generating a full project:

`pulumi convert --language {{language}} --generate-only`

- Display help:

`pulumi convert {{[-h|--help]}}`
