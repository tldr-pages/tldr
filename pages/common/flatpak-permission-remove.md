# flatpak-permission-remove

> Remove an entry from the Flatpak permission store, used by portals.
> See also: `flatpak-permission-show`, `flatpak-permission-reset`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-permission-remove>.

- Remove the entry with the given ID from a table of the permission store:

`flatpak permission-remove {{table}} {{id}}`

- Remove only the entry of a specific application:

`flatpak permission-remove {{table}} {{id}} {{com.example.App}}`
