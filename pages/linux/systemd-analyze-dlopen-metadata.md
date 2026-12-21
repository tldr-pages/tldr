# systemd-analyze dlopen-metadata

> Show the `dlopen()` metadata recorded in an ELF binary, listing the shared libraries it may load at runtime..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Show the dlopen metadata of a binary::

``systemd-analyze dlopen-metadata {{path/to/binary}}``
