# systemd-analyze capability

> List or translate Linux capability names and masks..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all capability names with their numbers::

``systemd-analyze capability``

- Translate a capability name to its number::

``systemd-analyze capability {{CAP_NET_ADMIN}}``

- Translate a capability mask to names::

``systemd-analyze capability --mask {{0x20000000}}``
