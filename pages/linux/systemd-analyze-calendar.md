# systemd-analyze calendar

> Normalize calendar expressions and show when they elapse next.
> Takes the same expressions as `OnCalendar=` in systemd timers.
> See also: `systemctl list-timers`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20calendar%20EXPRESSION...>.

- Show the normalized form of an expression and when it elapses next:

`systemd-analyze calendar "{{Mon..Fri *-*-* 09:00}}"`

- Check a shorthand expression:

`systemd-analyze calendar {{minutely|hourly|daily|weekly|monthly|...}}`

- Show the next 5 times an expression elapses:

`systemd-analyze calendar --iterations {{5}} "{{*-*-* 00:00:00}}"`

- Show when an expression elapses next after a given point in time:

`systemd-analyze calendar --base-time "{{2027-01-01 00:00:00}}" "{{expression}}"`

- Check several expressions at once:

`systemd-analyze calendar "{{expression1}}" "{{expression2}}"`
