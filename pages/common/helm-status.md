# helm status

> Display the status of a named release.
> More information: <https://helm.sh/docs/helm/helm_status/>.

- Show the status of a release:

`helm status {{release_name}}`

- Show the status of a release in a specific namespace:

`helm status {{release_name}} {{[-n|--namespace]}} {{namespace}}`

- Show the status of a specific revision of a release:

`helm status {{release_name}} --revision {{revision_number}}`

- Show the status of a release in JSON format:

`helm status {{release_name}} {{[-o|--output]}} json`
