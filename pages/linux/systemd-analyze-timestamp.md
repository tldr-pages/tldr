# systemd-analyze timestamp

> Parse a timestamp and show how far it is from now.
> See also: `systemd-analyze calendar`, `systemd-analyze timespan`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20timestamp%20TIMESTAMP...>.

- Convert a local date and time to Unix time:

`systemd-analyze timestamp "{{2027-01-01 09:00:00}}"`

- Convert a Unix timestamp in seconds to local time:

`systemd-analyze timestamp @{{1700000000}}`

- Convert a UTC timestamp to local time:

`systemd-analyze timestamp "{{2027-01-01 09:00:00}} UTC"`

- Show what time it was a given interval ago:

`systemd-analyze timestamp "{{30min}} ago"`

- Show the current time alongside midnight yesterday and tomorrow:

`systemd-analyze timestamp yesterday now tomorrow`
