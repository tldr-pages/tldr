# gradle check

> Run all verification tasks of a Gradle project, such as tests and linters.
> More information: <https://docs.gradle.org/current/userguide/base_plugin.html#sec:base_tasks>.

- Run all checks:

`gradle check`

- Run all checks and keep going after a failure to see every failing task:

`gradle check --continue`

- Run all checks for a specific subproject in a multi-project build:

`gradle :{{subproject}}:check`

- Run all checks with more detailed logging:

`gradle check {{[-i|--info]}}`
