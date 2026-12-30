# adb tcpip

> Restart adbd listening on TCP on the specified port.
> More information: <https://manned.org/adb>.

- Restart adbd listening on TCP on port 5555:

`adb tcpip 5555`

- Restart adbd listening on TCP on a custom port:

`adb tcpip {{port}}`

- Restart adbd listening on TCP on a specific device:

`adb -s {{serial_number}} tcpip {{port}}`
