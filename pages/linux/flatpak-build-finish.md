# flatpak build-finish

> Finalize a Flatpak build directory and configure application sandbox permissions.
> See also: `flatpak build-init`, `flatpak build`, `flatpak build-export`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-build-finish>.

- Finalize a build directory and set the default command to run:

`flatpak build-finish --command {{command}} {{path/to/build_directory}}`

- Grant access to a host socket (can be specified multiple times):

`flatpak build-finish --socket {{x11|wayland|fallback-x11|pulseaudio|...}} {{path/to/build_directory}}`

- Grant access to a host filesystem location:

`flatpak build-finish --filesystem {{home|host|xdg-download|path/to/directory}} {{path/to/build_directory}}`

- Share or unshare a host subsystem with the application:

`flatpak build-finish --{{share|unshare}} {{network|ipc}} {{path/to/build_directory}}`

- Expose a device subsystem such as GPU rendering to the application:

`flatpak build-finish --device {{dri|input|usb|kvm|shm|all}} {{path/to/build_directory}}`

- Require a minimum Flatpak version to install or update the finalized build:

`flatpak build-finish --require-version {{major.minor.micro}} {{path/to/build_directory}}`
