# systemd-analyze unit-gdb

> Invoke the GNU debugger on the main process of a running service..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Debug the main process of a service::

``sudo systemd-analyze unit-gdb {{service_name}}``
