# systemd-analyze timespan

> Show a duration in microseconds and in human-readable form.
> See also: `systemd-analyze timestamp`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20timespan%20EXPRESSION...>.

- Convert a number of seconds to a human-readable duration:

`systemd-analyze timespan {{5400}}`

- Convert milliseconds to microseconds:

`systemd-analyze timespan {{250}}ms`

- Combine several time units into a single duration:

`systemd-analyze timespan "{{1h 30min 15s}}"`

- Compare durations expressed in different units:

`systemd-analyze timespan {{90min}} {{1.5h}} {{5400s}}`
