# loginctl kill-session

> Send a signal to all processes of one or more sessions..
> See also: `loginctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Terminate all processes of a specific session::

``loginctl kill-session {{session_id}}``

- Send a specific signal to the processes of a session::

``loginctl kill-session --signal {{SIGKILL}} {{session_id}}``
