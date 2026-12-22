# busctl monitor

> Dump D-Bus messages being exchanged on the bus.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Monitor all messages on the system bus:

`busctl monitor`

- Monitor messages for one or more specific services:

`busctl monitor {{service1 service2 ...}}`

- Monitor messages on the user bus:

`busctl monitor --user {{service}}`

- Filter monitored messages using a D-Bus match rule:

`busctl monitor --match {{type='signal',interface='org.freedesktop.DBus'}}`

- Output captured messages in JSON format:

`busctl monitor --json={{short|pretty|off}}`
