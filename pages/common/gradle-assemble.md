# gradle assemble

> Build all outputs of a Gradle project without running tests.
> More information: <https://docs.gradle.org/current/userguide/base_plugin.html#sec:base_tasks>.

- Assemble all outputs of the project:

`gradle assemble`

- Perform a clean assemble:

`gradle clean assemble`

- Assemble a specific subproject in a multi-project build:

`gradle :{{subproject}}:assemble`

- Assemble without accessing the network:

`gradle assemble --offline`
