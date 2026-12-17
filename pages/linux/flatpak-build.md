# flatpak build

> Run a build command inside an initialized Flatpak build directory.
> See also: `flatpak build-init`, `flatpak build-finish`, `flatpak-builder`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-build>.

- Run a command inside an initialized build directory:

`flatpak build {{path/to/build_directory}} {{command}}`

- Run a command with an environment variable set in the build sandbox:

`flatpak build --env {{VARIABLE}}={{value}} {{path/to/build_directory}} {{command}}`

- Add a custom bind mount from the host into the build sandbox:

`flatpak build --bind-mount {{path/to/dest}}={{path/to/source}} {{path/to/build_directory}} {{command}}`

- Kill the build process and its children when the parent process exits:

`flatpak build {{[-p|--die-with-parent]}} {{path/to/build_directory}} {{command}}`

- Print debug information while running the build command:

`flatpak build {{[-v|--verbose]}} {{path/to/build_directory}} {{command}}`
