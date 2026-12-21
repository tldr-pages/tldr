# loginctl show-session

> Show properties of one or more sessions as key-value pairs..
> See also: `loginctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Show all properties of a specific session::

``loginctl show-session {{session_id}}``

- Show only the value of a specific property::

``loginctl show-session {{session_id}} --property {{Type}} --value``
