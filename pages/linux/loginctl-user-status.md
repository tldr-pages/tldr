# loginctl user-status

> Show status information and recent log entries for a logged in user.
> See also: `loginctl show-user`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Show the status of a specific user, including their sessions:

`loginctl user-status {{username}}`

- Show the status of a user identified by their UID:

`loginctl user-status {{1000}}`
