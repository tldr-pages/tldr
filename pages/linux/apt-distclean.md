# apt distclean

> Remove all downloaded package lists, except for the release files.
> The `Release`, `Release.gpg` and `InRelease` files in `/var/lib/apt/lists` are kept for security reasons.
> See also: `apt clean`, `apt autoclean`.
> More information: <https://manned.org/apt.8>.

- Remove the downloaded package lists:

`sudo apt distclean`

- Simulate removing the package lists without deleting any files:

`apt distclean {{[-s|--simulate]}}`

- Remove the package lists quietly, producing output suitable for logging:

`sudo apt distclean {{[-q|--quiet]}}`

- Remove the package lists from a specific directory:

`sudo apt distclean -o {{Dir::State::Lists}}={{path/to/directory}}`
