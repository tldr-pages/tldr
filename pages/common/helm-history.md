# helm history

> Fetch the revision history of a release.
> More information: <https://helm.sh/docs/helm/helm_history/>.

- Show the revision history of a release:

`helm history {{release_name}}`

- Show the last 5 revisions of a release:

`helm history {{release_name}} --max 5`

- Show the revision history of a release in a specific namespace:

`helm history {{release_name}} {{[-n|--namespace]}} {{namespace}}`

- Show which revision each entry was rolled back to:

`helm history {{release_name}} --show-rollback-revision`

- Show the revision history in JSON format:

`helm history {{release_name}} {{[-o|--output]}} json`
