# flatpak build-export

> Export a finalized Flatpak build directory to an OSTree repository.
> See also: `flatpak build-finish`, `flatpak build-bundle`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-build-export>.

- Export a finalized build directory into an OSTree repository:

`flatpak build-export {{path/to/repository}} {{path/to/build_directory}}`

- Export a build to a specific branch with a commit subject and body:

`flatpak build-export {{[-s|--subject]}} "{{subject}}" {{[-b|--body]}} "{{body}}" {{path/to/repository}} {{path/to/build_directory}} {{branch}}`

- Sign the exported commit with a GPG key:

`flatpak build-export --gpg-sign {{key_id}} {{path/to/repository}} {{path/to/build_directory}}`

- Export a runtime instead of an application:

`flatpak build-export {{[-r|--runtime]}} {{path/to/repository}} {{path/to/build_directory}}`

- Update the AppStream metadata branch after exporting:

`flatpak build-export --update-appstream {{path/to/repository}} {{path/to/build_directory}}`

- Mark the exported build as end-of-life with a reason:

`flatpak build-export --end-of-life "{{reason}}" {{path/to/repository}} {{path/to/build_directory}}`
