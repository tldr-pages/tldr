# loginctl session-status

> Show the status of login sessions, with their processes and recent log entries.
> See also: `loginctl list-sessions`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html#session-status%20%5BID%E2%80%A6%5D>.

- Show the status of the current session:

`loginctl session-status`

- Show the status of a specific session:

`loginctl session-status {{session_id}}`

- Show the status of a session with more log entries:

`loginctl session-status {{session_id}} {{[-n|--lines]}} {{50}}`

- Show the status of a session without shortening long lines:

`loginctl session-status {{session_id}} {{[-l|--full]}}`
