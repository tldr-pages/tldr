# resolvectl monitor

> Show a continuous stream of local client DNS resolution queries and their responses.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Monitor local DNS queries and responses in real time:

`resolvectl monitor`

- Monitor local DNS queries and output results in JSON format:

`resolvectl --json {{pretty|short}} monitor`

- Monitor unsuccessful DNS queries using `jq`:

`resolvectl --json short monitor | jq 'select(.state != "success")'`
