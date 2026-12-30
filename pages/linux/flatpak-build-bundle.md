# flatpak build-bundle

> Create a single-file Flatpak bundle or OCI image from a local repository.
> See also: `flatpak build-export`, `flatpak install`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-build-bundle>.

- Create a single-file `.flatpak` bundle for an application from a local repository:

`flatpak build-bundle {{path/to/repository}} {{path/to/file}}.flatpak {{com.example.app}}`

- Create a bundle for a specific branch and architecture:

`flatpak build-bundle --arch {{x86_64|aarch64}} {{path/to/repository}} {{path/to/file}}.flatpak {{com.example.app}} {{branch}}`

- Set the repository URL for future updates and runtime installation:

`flatpak build-bundle --repo-url {{https://example.com/repo}} --runtime-repo {{https://example.com/repo.flatpakrepo}} {{path/to/repository}} {{path/to/file}}.flatpak {{com.example.app}}`

- Embed a GPG public key file into the bundle:

`flatpak build-bundle --gpg-keys {{path/to/key.gpg}} {{path/to/repository}} {{path/to/file}}.flatpak {{com.example.app}}`

- Export a runtime instead of an application:

`flatpak build-bundle --runtime {{path/to/repository}} {{path/to/file}}.flatpak {{org.example.Runtime}}`

- Export to an OCI image with a specific layer compression algorithm:

`flatpak build-bundle --oci --oci-layer-compress {{gzip|zstd}} {{path/to/repository}} {{path/to/bundle_directory}} {{com.example.app}}`
