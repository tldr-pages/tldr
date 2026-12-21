# bootctl update

> Update the systemd-boot bootloader installed on the EFI system partition to the version shipped with the host system.
> See also: `bootctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Update systemd-boot to the latest available version:

`sudo bootctl update`

- Exit successfully even when no installed version of systemd-boot is found (e.g. when scripting across heterogeneous machines):

`sudo bootctl update --graceful`
