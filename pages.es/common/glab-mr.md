# glab mr

> Gestiona las solicitudes de fusión de GitLab.
> Algunos subcomandos, como `create`, cuentan con su propia documentación de uso.
> Más información: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/mr/_index.md>.

- Crear una solicitud de fusión:

`glab mr create`

- Descarga una solicitud de fusión específica de forma local:

`glab {{[co|mr checkout]}} {{mr_numero}}`

- Descarga una solicitud de fusión de un repositorio específico:

`glab {{[co|mr checkout]}} {{mr_number}} {{[-R|--repo]}} {{repo_propietario}}/{{repositorio}}`

- Muestra los cambios realizados en la solicitud de fusión:

`glab mr diff`

- Aprueba la solicitud de fusión para la rama actual:

`glab mr approve`

- Fusiona de forma interactiva la solicitud de fusión asociada a la rama actual:

`glab mr merge`

- Edita una solicitud de fusión de forma interactiva:

`glab mr update`

- Edita la rama de destino de una solicitud de fusión:

`glab mr update --target-branch {{nombre_rama}}`
