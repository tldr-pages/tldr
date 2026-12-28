# resolvectl statistics

> Display general DNS resolver statistics, including transactions, cache, and DNSSEC verdicts.
> Note: `systemd-resolved.service` must be running.
> See also: `resolvectl reset-statistics`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show general resolver statistics:

`resolvectl statistics`

- Show resolver statistics without piping output into a pager:

`resolvectl --no-pager statistics`
