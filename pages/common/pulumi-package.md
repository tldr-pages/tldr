# pulumi package

> Work with Pulumi packages.
> See also: `pulumi plugin`.
> More information: <https://www.pulumi.com/docs/iac/cli/commands/pulumi_package/>.

- Add a package to the current project and generate its local SDK:

`pulumi package add {{package_name|path/to/schema.json}}`

- Generate a SDK from a package schema or provider:

`pulumi package gen-sdk {{path/to/schema.json|provider_name}} --language {{nodejs|python|go|dotnet|java}}`

- Generate a SDK into a specific directory:

`pulumi package gen-sdk {{path/to/schema.json}} {{[-o|--out]}} {{path/to/directory}}`

- Get the schema of a package:

`pulumi package get-schema {{package_name}}`

- Get the mapping information of a provider for a given conversion key:

`pulumi package get-mapping {{key}} {{provider_name}}`

- Publish a package to the Pulumi Registry:

`pulumi package publish {{path/to/provider}}`

- Display help:

`pulumi package {{[-h|--help]}}`
