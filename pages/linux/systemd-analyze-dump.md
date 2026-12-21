# systemd-analyze dump

> Dump the complete state of the system or user manager, including all units and jobs..
> > See also: `systemd-analyze`, `systemctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Dump the state of the system manager to a file::

``systemd-analyze dump > {{path/to/dump.txt}}``

- Dump the state of only the user manager::

``systemd-analyze dump --user > {{path/to/dump.txt}}``
