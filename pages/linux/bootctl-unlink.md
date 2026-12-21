# bootctl unlink

> Remove the boot loader entry (and type1/2 links) created for a kernel image installed with `kernel-install`.
> See also: `bootctl`, `bootctl cleanup`.
> > More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Remove the boot entry of a specific kernel:

`sudo bootctl unlink {{kernel_version}}`
