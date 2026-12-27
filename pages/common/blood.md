# blood

> Build, check, and test projects written in the Blood programming language.
> More information: <https://github.com/anomalyco/blood#get-started>.

- Create a new project:

`blood new {{project_name}}`

- Build and run the project in the current directory:

`blood run`

- Check types and ownership without building an executable:

`blood check`

- Run the project's tests:

`blood test`

- Run tests whose names contain a given string:

`blood test -k "{{text}}"`

- Build the project's default executable and specify its output path:

`blood build -o {{path/to/executable}}`

- Add a first-party package as a dependency:

`blood pkg add {{csv}}`

- Display the getting-started guide:

`blood guide`
