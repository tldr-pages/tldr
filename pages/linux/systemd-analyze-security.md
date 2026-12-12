# systemd-analyze security

> Analyze the security and sandboxing settings of service units.
> Shows an overall exposure level from 0.0 (strongly sandboxed) to 10.0 (not sandboxed).
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20security%20%5BUNIT...%5D>.

- Show the exposure level of all loaded services:

`systemd-analyze security`

- Show a detailed security analysis of a specific service:

`systemd-analyze security {{unit}}`

- Analyze a unit file without relying on the running service manager:

`systemd-analyze security --offline true {{path/to/file.service}}`

- Exit with a non-zero status if the exposure level is above a threshold (on a scale of 0 to 100):

`systemd-analyze security --offline true --threshold {{50}} {{path/to/file.service}}`

- Print the analysis table as JSON:

`systemd-analyze security --json {{pretty|short}} {{unit}}`

- Analyze a service using custom weights from a JSON security policy:

`systemd-analyze security --security-policy {{path/to/policy.json}} {{unit}}`

- Analyze a unit file located under an alternate root directory:

`systemd-analyze security --offline true --root {{path/to/root}} {{unit}}`
