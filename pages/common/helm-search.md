# helm search

> Search for helm charts in Artifact Hub or in locally added repositories.
> See also: `helm repo`.
> More information: <https://helm.sh/docs/helm/helm_search/>.

- Search Artifact Hub for charts matching a keyword:

`helm search hub {{keyword}}`

- Search Artifact Hub and display the repository URL of each chart:

`helm search hub {{keyword}} --list-repo-url`

- List all charts in the added repositories:

`helm search repo`

- Search the added repositories for charts matching a keyword:

`helm search repo {{keyword}}`

- Display all versions of each matching chart:

`helm search repo {{keyword}} {{[-l|--versions]}}`

- Include pre-release versions in the results:

`helm search repo {{keyword}} --devel`

- Search for charts that satisfy a version constraint:

`helm search repo {{keyword}} --version "{{^1.0.0}}"`

- Display the results in JSON or YAML format:

`helm search repo {{keyword}} {{[-o|--output]}} {{json|yaml}}`
