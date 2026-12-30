# adb sideload

> Sideload a full OTA package to a device in sideload mode.
> More information: <https://manned.org/adb>.

- Reboot the device into sideload mode:

`adb reboot sideload`

- Sideload an OTA package:

`adb sideload {{path/to/update.zip}}`

- Sideload an OTA package to a specific device:

`adb -s {{serial_number}} sideload {{path/to/update.zip}}`
