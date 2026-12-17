# bootctl install

> Install `systemd-boot` into the EFI System Partition (ESP).
> Copies the bootloader binaries, creates a fallback loader, and adds a UEFI boot entry at the top of the boot order.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Install `systemd-boot` into the default EFI System Partition:

`sudo bootctl install`

- Install `systemd-boot` into a specific EFI System Partition:

`sudo bootctl --esp-path={{/path/to/efi_system_partition}} install`

- Install `systemd-boot` with a separate Extended Boot Loader Partition (XBOOTLDR):

`sudo bootctl --esp-path={{/path/to/efi_system_partition}} --boot-path={{/path/to/boot_partition}} install`

- Install `systemd-boot` without modifying EFI boot variables:

`sudo bootctl --no-variables install`

- Install `systemd-boot` into a specific root directory or disk image:

`sudo bootctl --root={{/path/to/root}} install`
