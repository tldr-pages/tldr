# fsck.cramfs

> Check a compressed ROM filesystem.
> More information: <https://manned.org/fsck.cramfs>.

- Check a filesystem image:

`sudo fsck.cramfs {{path/to/filesystem_image}}`

- Check a filesystem image, being more [v]erbose:

`sudo fsck.cramfs -v {{path/to/filesystem_image}}`

- Check a filesystem image using a specific [b]lock size:

`sudo fsck.cramfs -b {{4096}} {{path/to/filesystem_image}}`

- Test uncompression of a filesystem image and extract its contents into a directory:

`sudo fsck.cramfs --extract={{path/to/directory}} {{path/to/filesystem_image}}`
