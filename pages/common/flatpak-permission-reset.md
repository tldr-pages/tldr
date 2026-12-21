# flatpak-permission-reset

> Remove all permissions of an application from the Flatpak permission store.
> See also: `flatpak-permission-show`, `flatpak-permission-remove`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-permission-reset>.

- Reset all permissions of a specific application:

`flatpak permission-reset {{com.example.App}}`

- Reset the permissions of all applications:

`flatpak permission-reset --all`
