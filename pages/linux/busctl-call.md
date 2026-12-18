# busctl call

> Invoke a D-Bus method and show the response.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Call a method with no arguments:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}}`

- Call a method with typed arguments using a D-Bus signature:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} {{signature}} {{value1 value2 ...}}`

- Call a method on the user bus:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} --user`

- Suppress the reply payload while still printing errors and returning an exit code:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} {{[-q|--quiet]}}`

- Show the response in a multi-line verbose format:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} --verbose`

- Output the response as JSON:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} --json {{short|pretty|off}}`

- Send the call without waiting for a reply:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} --expect-reply no`

- Set a custom timeout (defaults to `25s`):

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}} --timeout {{5s}}`
