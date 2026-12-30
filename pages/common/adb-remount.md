# adb remount

> Remount the device's partitions read-write.
> More information: <https://manned.org/adb>.

- Remount the partitions read-write:

`adb remount`

- Remount the partitions of a specific device read-write:

`adb -s {{serial_number}} remount`

- Remount the partitions read-write and automatically reboot the device:

`adb remount -R`
