# flatpak-make-current

> Make a specific branch of an installed Flatpak application current, so its exported files (desktop files, icons) are visible to the host.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-make-current>.

- Make a specific branch of an application current:

`flatpak make-current {{com.example.App}} {{stable}}`

- Make a branch current for the user installation instead of the system-wide installation:

`flatpak make-current --user {{com.example.App}} {{stable}}`
