# networkctl status

> Show information about network links or the overall network status.
> See also: `networkctl list`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#status%20PATTERN%E2%80%A6>.

- Show the overall network status:

`networkctl status`

- Show the status of a specific interface:

`networkctl status {{interface}}`

- Show the status of interfaces matching a `glob` pattern:

`networkctl status '{{eth*}}'`

- Show the status of all links:

`networkctl status {{[-a|--all]}}`

- Show link statistics along with the status:

`networkctl status {{interface}} {{[-s|--stats]}}`

- Show a specific number of journal log lines for an interface (default is 10):

`networkctl status {{interface}} {{[-n|--lines]}} {{20}}`

- Do not ellipsize the output:

`networkctl status {{interface}} {{[-l|--full]}}`

- Output status information in JSON format:

`networkctl status --json {{short|pretty|off}}`
