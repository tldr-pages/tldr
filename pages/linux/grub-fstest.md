# grub-fstest

> Debug tool for GRUB filesystem drivers.
> More information: <https://man.archlinux.org/man/grub-fstest.1>.

- List files in a directory inside a disk image:

`grub-fstest {{path/to/image}} ls {{/path/to/directory}}`

- Print a file from a disk image to `stdout`:

`grub-fstest {{path/to/image}} cat {{/path/to/file}}`

- Get the CRC32 checksum of a file:

`grub-fstest {{path/to/image}} crc {{/path/to/file}}`

- Display the blocklist of a file:

`grub-fstest {{path/to/image}} blocklist {{/path/to/file}}`

- Compare a file in the image with a local file (prints an error if they differ):

`grub-fstest {{path/to/image}} cmp {{/path/to/file}} {{path/to/local_file}}`

- Copy a file out of the image to a local file:

`grub-fstest {{path/to/image}} cp {{/path/to/file}} {{path/to/local_file}}`

- Copy part of a file out of the image, skipping the first bytes and limiting how many are copied:

`grub-fstest {{[-s|--skip]}} {{bytes_to_skip}} {{[-n|--length]}} {{bytes_to_copy}} {{path/to/image}} cp {{/path/to/file}} {{path/to/local_file}}`

- Display help:

`grub-fstest {{[-?|--help]}}`
