# helm test

> Run the tests for a release.
> More information: <https://helm.sh/docs/helm/helm_test/>.

- Run the tests for a release:

`helm test {{release_name}}`

- Run the tests for a release in a specific namespace:

`helm test {{release_name}} {{[-n|--namespace]}} {{namespace}}`

- Run the tests and display the logs from the test pods:

`helm test {{release_name}} --logs`

- Run only the tests with a specific name:

`helm test {{release_name}} --filter {{name=test_name}}`

- Set the timeout for the tests:

`helm test {{release_name}} --timeout {{5m}}`
