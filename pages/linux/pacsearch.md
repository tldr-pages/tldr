# pacsearch

> Search for packages in both the sync and local `pacman` databases.
> See also: `pacman`.
> More information: <https://manned.org/pacsearch>.

- Search for a package by name or description:

`pacsearch {{pattern}}`

- Search for packages matching a `regular expression`:

`pacsearch "{{^regex}}"`

- Search without colored output:

`pacsearch {{[-n|--nocolor]}} {{pattern}}`

- Display help:

`pacsearch {{[-h|--help]}}`
