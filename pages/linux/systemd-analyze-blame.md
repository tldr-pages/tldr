# systemd-analyze blame

> Print the initialization time of each unit, sorted by the time they took to initialize.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Show system units sorted by the time they took to initialize:

`systemd-analyze blame`

- Show user units instead of system units:

`systemd-analyze blame --user`

- Limit the output to a specific number of units:

`systemd-analyze blame --no-pager {{n}}`
