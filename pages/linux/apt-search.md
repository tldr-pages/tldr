# apt search

> Search for packages by name or description in the list of available packages.
> More information: <https://manned.org/apt.8>.

- Search for packages whose name or description matches a `regex`:

`apt search {{regex}}`

- Search for packages matching all of multiple `regex` patterns:

`apt search {{regex1 regex2 ...}}`

- Search for packages by name only, ignoring their long descriptions:

`apt search {{[-n|--names-only]}} {{regex}}`
