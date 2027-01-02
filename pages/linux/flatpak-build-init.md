# flatpak build-init

> Initialize a Flatpak application build directory.
> See also: `flatpak build`, `flatpak build-finish`, `flatpak build-export`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-build-init>.

- Initialize a build directory for an application using a specific SDK and runtime:

`flatpak build-init {{path/to/build_directory}} {{com.example.app}} {{org.freedesktop.Sdk}} {{org.freedesktop.Platform}} {{24.08}}`

- Initialize a build directory for a specific architecture:

`flatpak build-init --arch {{x86_64|aarch64}} {{path/to/build_directory}} {{com.example.app}} {{sdk}} {{runtime}} {{branch}}`

- Initialize a build directory with a writable copy of the SDK:

`flatpak build-init {{[-w|--writable-sdk]}} {{path/to/build_directory}} {{com.example.app}} {{sdk}} {{runtime}} {{branch}}`

- Initialize a build directory using files from an existing base application:

`flatpak build-init --base {{com.example.base_app}} --base-version {{branch}} {{path/to/build_directory}} {{com.example.app}} {{sdk}} {{runtime}} {{branch}}`

- Re-initialize the SDK and `var` directories in an existing build directory:

`flatpak build-init --update {{path/to/build_directory}} {{com.example.app}} {{sdk}} {{runtime}} {{branch}}`

- Initialize a build directory for a runtime or extension instead of an application:

`flatpak build-init --type {{runtime|extension}} {{path/to/build_directory}} {{org.example.id}} {{sdk}} {{runtime}} {{branch}}`
