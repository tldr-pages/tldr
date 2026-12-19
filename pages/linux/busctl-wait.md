# busctl wait

> Wait for a D-Bus signal to be emitted.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Wait for the next matching signal from any sender:

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}}`

- Wait for a signal from a specific service:

`busctl wait {{service}} {{path/to/object}} {{interface_name}} {{signal_name}}`

- Wait for a signal on the user bus:

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}} --user`

- Wait for a set number of signals (or `infinity` to keep listening):

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}} {{[-N|--limit-messages]}} {{number|infinity}}`

- Stop waiting after a timeout:

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}} --timeout {{30s}}`

- Suppress the signal payload and only wait for the event:

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}} {{[-q|--quiet]}}`

- Output received signal data as JSON:

`busctl wait {{path/to/object}} {{interface_name}} {{signal_name}} --json {{short|pretty|off}}`
