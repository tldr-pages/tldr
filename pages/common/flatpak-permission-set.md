# flatpak-permission-set

> Set the permissions of an application in an entry of the Flatpak permission store.
> See also: `flatpak-permission-show`, `flatpak-permission-reset`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-permission-set>.

- Set permissions for a specific application in a permission store entry:

`flatpak permission-set {{table}} {{id}} {{com.example.App}} {{permission}}`

- Set permissions for the user installation instead of the system-wide installation:

`flatpak permission-set --user {{table}} {{id}} {{com.example.App}} {{permission}}`
