# systemd-analyze critical-chain

> Print the chain of serialized jobs that delayed the boot or the start of a unit the most.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Show the critical chain of the default boot target:

`systemd-analyze critical-chain`

- Show the critical chain of a specific unit:

`systemd-analyze critical-chain {{networking.service}}`

- Show the critical chain for user units instead of system units:

`systemd-analyze critical-chain --user`
