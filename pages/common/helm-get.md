# helm get

> Download extended information about a named Helm release.
> More information: <https://helm.sh/docs/helm/helm_get/>.

- Get all information about a release:

`helm get all {{release_name}}`

- Get the values supplied to a release:

`helm get values {{release_name}}`

- Get the computed values of a release, including chart defaults:

`helm get values {{release_name}} {{[-a|--all]}}`

- Get the generated manifest of a release:

`helm get manifest {{release_name}}`

- Get the notes of a release:

`helm get notes {{release_name}}`

- Get the hooks of a release:

`helm get hooks {{release_name}}`

- Get the metadata of a release:

`helm get metadata {{release_name}}`

- Get the values of a specific revision of a release:

`helm get values {{release_name}} --revision {{revision}}`
