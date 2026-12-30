# fsck.minix

> Check the consistency of a Minix filesystem. The filesystem should be unmounted.
> More information: <https://manned.org/fsck.minix>.

- Check a filesystem, reporting any problems:

`sudo fsck.minix {{/dev/sdXN}}`

- Check a filesystem and [l]ist all filenames:

`sudo fsck.minix -l {{/dev/sdXN}}`

- Check a filesystem and [a]utomatically repair any problems:

`sudo fsck.minix -a {{/dev/sdXN}}`

- Check a filesystem and interactively [r]epair any problems:

`sudo fsck.minix -r {{/dev/sdXN}}`

- Output super-block information for a filesystem:

`sudo fsck.minix -s {{/dev/sdXN}}`

- [f]orce checking a filesystem even if it seems clean:

`sudo fsck.minix -f {{/dev/sdXN}}`
