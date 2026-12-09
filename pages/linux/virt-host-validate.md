# virt-host-validate

> Validate that the host is configured to run `libvirt` hypervisor drivers.
> More information: <https://libvirt.org/manpages/virt-host-validate.html>.

- Validate host configuration for all known hypervisor drivers:

`sudo virt-host-validate`

- Validate host configuration for a specific hypervisor driver (`qemu`, `lxc`, or `bhyve`):

`sudo virt-host-validate {{qemu}}`

- Suppress output for passing checks and only display failures:

`sudo virt-host-validate {{[-q|--quiet]}}`

- Display version:

`virt-host-validate {{[-v|--version]}}`

- Display help:

`virt-host-validate {{[-h|--help]}}`
