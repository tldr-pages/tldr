# loginctl kill-user

> Send a signal to all processes of a logged in user..
> See also: `loginctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Terminate all processes of a specific user::

``sudo loginctl kill-user {{username}}``

- Send a specific signal to the user's processes::

``sudo loginctl kill-user --signal {{SIGKILL}} {{username}}``
