# helm lint

> Examine a Helm chart for possible issues.
> More information: <https://helm.sh/docs/helm/helm_lint/>.

- Lint a chart in a directory:

`helm lint {{path/to/chart_directory}}`

- Lint a chart with custom values:

`helm lint {{path/to/chart_directory}} {{[-f|--values]}} {{path/to/values.yaml}}`

- Lint a chart with values set on the command line:

`helm lint {{path/to/chart_directory}} --set {{key1}}={{value1}},{{key2}}={{value2}}`

- Lint a chart, treating warnings as errors:

`helm lint {{path/to/chart_directory}} --strict`

- Lint a chart and its dependent charts:

`helm lint {{path/to/chart_directory}} --with-subcharts`

- Lint a chart against a specific Kubernetes version:

`helm lint {{path/to/chart_directory}} --kube-version {{kubernetes_version}}`
