# gh pr

> Gestiona las solicitudes de incorporación de cambios (pull requests) de GitHub.
> Algunos subcomandos, como `create`, cuentan con su propia documentación de uso.
> Más información: <https://cli.github.com/manual/gh_pr>.

- Crea una solicitud de incorporación de cambios:

`gh pr {{[new|create]}}`

- Descarga una solicitud de incorporación de cambios concreta a nivel local:

`gh {{[co|pr checkout]}} {{pr_number|url|branch}}`

- Muestra los cambios realizados en la solicitud de incorporación de cambios para la rama actual:

`gh pr diff`

- Aprueba la solicitud de incorporación de cambios para la rama actual:

`gh pr review {{[-a|--approve]}}`

- Fusiona de forma interactiva la solicitud de incorporación de cambios asociada a la rama actual:

`gh pr merge`

- Edita una solicitud de incorporación de cambios de forma interactiva:

`gh pr edit`

- Edita la rama base de una solicitud de incorporación de cambios:

`gh pr edit {{[-B|--base]}} {{nombre_de_la_rama}}`

- Comprueba el estado de las solicitudes de incorporación de cambios del repositorio actual:

`gh pr status`
