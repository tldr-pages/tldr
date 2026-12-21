# flatpak-permission-show

> Show the dynamic permissions of an application stored in the Flatpak permission store.
> See also: `flatpak-permission-set`, `flatpak-permission-remove`, `flatpak-permission-reset`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-permission-show>.

- List the permissions granted to a specific application:

`flatpak permission-show {{com.example.App}}`

- List the permissions granted to a specific application for the user installation:

`flatpak permission-show --user {{com.example.App}}`
