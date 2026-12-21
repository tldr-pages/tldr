# loginctl activate

> Bring a session into the foreground, as if switched to with the virtual terminal keys..
> See also: `loginctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Bring a specific session into the foreground::

``loginctl activate {{session_id}}``

- Bring the newest session of a specific user into the foreground::

``loginctl activate --user {{username}}``
