# bootctl cleanup

> Remove the obsolete files from the EFI system partition that no installed kernel or boot entry refers to.
> See also: `bootctl`, `bootctl unlink`.
> > More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Clean up obsolete kernel files from the EFI system partition (dry run implied without `--no-dry-run`):

`sudo bootctl cleanup`

- Really delete the obsolete files:

`sudo bootctl cleanup --no-dry-run`
