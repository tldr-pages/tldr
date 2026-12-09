# apt autoclean

> Clear out the local repository of retrieved package files that can no longer be downloaded.
> Unlike `apt clean`, it keeps the files that are still available, so the cache does not grow out of control.
> See also: `apt clean`.
> More information: <https://manned.org/apt.8>.

- Remove obsolete package files from the local cache:

`sudo apt autoclean`

- Simulate removing obsolete package files without deleting anything:

`apt autoclean {{[-s|--simulate]}}`

- Remove obsolete package files quietly, producing output suitable for logging:

`sudo apt autoclean {{[-q|--quiet]}}`

- Remove obsolete package files using a specific configuration file:

`sudo apt autoclean {{[-c|--config-file]}} {{path/to/apt.conf}}`
