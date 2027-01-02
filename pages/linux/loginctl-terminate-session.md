# loginctl terminate-session

> End login sessions by killing their processes.
> See also: `loginctl terminate-user`, `loginctl list-sessions`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html#terminate-session%20ID%E2%80%A6>.

- Terminate a specific session:

`sudo loginctl terminate-session {{session_id}}`

- Terminate multiple sessions:

`sudo loginctl terminate-session {{session_id1 session_id2 ...}}`
