# helm version

> Display version and build information for Helm.
> More information: <https://helm.sh/docs/helm/helm_version/>.

- Display the Helm version and build details:

`helm version`

- Display the version with an abbreviated Git commit hash:

`helm version --short`

- Display only the version number without build metadata:

`helm version --template "\{\{.Version\}\}"`

- Display the full Git commit hash used to build Helm:

`helm version --template "\{\{.GitCommit\}\}"`
