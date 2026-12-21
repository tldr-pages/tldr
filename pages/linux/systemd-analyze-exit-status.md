# systemd-analyze exit-status

> List the process exit status and service result names understood by systemd, or translate between them..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all exit status and service result names::

``systemd-analyze exit-status``

- Translate specific status names or numbers::

``systemd-analyze exit-status {{SIGHUP}} {{2}}``
