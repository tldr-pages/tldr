# flatpak-create-usb

> Copy installed Flatpak apps and runtimes onto removable media, together with their dependencies and metadata.
> See also: `flatpak-install`.
> More information: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-create-usb>.

- Copy an application onto a mounted USB drive for offline installation elsewhere:

`flatpak create-usb {{/run/media/user/disk}} {{com.example.App}}`

- Copy a runtime using its full ref:

`flatpak create-usb {{/run/media/user/disk}} {{runtime/org.freedesktop.Platform/x86_64/23.08}}`
