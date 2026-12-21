# systemd-analyze unit-shell

> Open an interactive shell inside the control group of a running service, using the service's own resource settings..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Open a shell inside a running service::

``sudo systemd-analyze unit-shell {{service_name}}``
