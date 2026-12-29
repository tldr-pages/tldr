# helm package

> Package a Helm chart directory into a versioned chart archive.
> More information: <https://helm.sh/docs/helm/helm_package/>.

- Package a chart from a directory:

`helm package {{path/to/chart_directory}}`

- Package a chart and write the archive to a specific directory:

`helm package {{path/to/chart_directory}} {{[-d|--destination]}} {{path/to/output_directory}}`

- Package a chart with a specific version:

`helm package {{path/to/chart_directory}} --version {{1.2.3}}`

- Package a chart, updating its dependencies first:

`helm package {{path/to/chart_directory}} {{[-u|--dependency-update]}}`

- Package and sign a chart with a PGP key:

`helm package {{path/to/chart_directory}} --sign --key {{key_name}} --keyring {{path/to/keyring.gpg}}`
