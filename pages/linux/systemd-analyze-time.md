# systemd-analyze time

> Show the time spent in the kernel, initrd and userspace when booting, or the last shutdown..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Show the boot time breakdown::

``systemd-analyze time``

- Show how long the last system shutdown took::

``systemd-analyze time --world``
