# hyprwayland-scanner

> Generate C++ sources and headers for Wayland protocol specifications.
> Similar to `wayland-scanner`, but generates safe C++ implementations.
> More information: <https://wiki.hypr.land/hypr-ecosystem/dev/hyprwayland-scanner/>.

- Generate server-side C++ sources and headers for a protocol:

`hyprwayland-scanner {{path/to/protocol.xml}} {{path/to/output_directory}}`

- Generate client-side C++ sources and headers for a protocol:

`hyprwayland-scanner {{[-c|--client]}} {{path/to/protocol.xml}} {{path/to/output_directory}}`

- Use Wayland-style `snake_case` enum names instead of `camelCase`:

`hyprwayland-scanner --wayland-enums {{path/to/protocol.xml}} {{path/to/output_directory}}`
