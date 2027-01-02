# bootctl link

> Create Type #1 boot loader entries pointing to a Unified Kernel Image (UKI).
> Note: The UKI and sidecar resources are copied into the ESP or XBOOTLDR partition.
> More information: <https://freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Create boot loader entries from a UKI file:

`sudo bootctl link {{path/to/kernel.efi}}`

- Override the entry title and version in the generated configuration:

`sudo bootctl link --entry-title="{{Custom Title}}" --entry-version="{{1.0.0}}" {{path/to/kernel.efi}}`

- Attach additional sidecar resources (system extensions, configuration extensions, or credentials):

`sudo bootctl link --extra={{path/to/extension.sysext.raw}} {{path/to/kernel.efi}}`

- Initialize the boot counting `tries-left` counter for the generated entry:

`sudo bootctl link --tries-left={{3}} {{path/to/kernel.efi}}`

- Set the minimum free space required to remain on the target partition after linking:

`sudo bootctl link --keep-free={{100M}} {{path/to/kernel.efi}}`
