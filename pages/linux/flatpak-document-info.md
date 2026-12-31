# flatpak document-info

> Show the document ID, paths, and application permissions for an exported file.
> See also: `flatpak documents`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-document-info>.

- Look up an exported file by its original path:

`flatpak document-info {{path/to/file}}`

- Look up an exported file by its path in the document portal:

`flatpak document-info /run/user/$UID/doc/{{document_id}}/{{filename}}`
