# bootctl

> Control EFI firmware boot settings and manage boot loader.
> See also: `kernel-install`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Show information about the system firmware and the bootloaders:

`bootctl`

- Show all available bootloader entries:

`bootctl list`

- Set a boot entry as the default to boot into:

`sudo bootctl set-default {{entry_id}}`

- Set a boot entry as the default for the next boot only:

`sudo bootctl set-oneshot {{entry_id}}`

- Set a flag to boot into the system firmware on the next boot (similar to `sudo systemctl reboot --firmware-setup`):

`sudo bootctl reboot-to-firmware true`

- Install `systemd-boot` into the EFI system partition:

`sudo bootctl install`

- Update all installed versions of `systemd-boot` to the latest version:

`sudo bootctl update`

- Remove all installed versions of `systemd-boot` from the EFI system partition:

`sudo bootctl remove`
