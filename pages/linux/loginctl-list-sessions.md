# loginctl list-sessions

> List the current login sessions.
> See also: `loginctl session-status`, `loginctl list-users`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html#list-sessions>.

- List all current sessions:

`loginctl list-sessions`

- List sessions without the header and footer:

`loginctl list-sessions --no-legend`

- List sessions on a remote host:

`loginctl list-sessions {{[-H|--host]}} {{hostname}}`
