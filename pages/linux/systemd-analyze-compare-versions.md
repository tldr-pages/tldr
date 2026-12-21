# systemd-analyze compare-versions

> Compare two version strings using the RPM version comparison algorithm, or test a version against an operator..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Compare two versions with an operator (`lt`, `le`, `eq`, `ne`, `ge`, `gt`)::

``systemd-analyze compare-versions {{1.2-1}} {{lt}} {{1.3}}``

- Test whether a version satisfies a constraint::

``systemd-analyze compare-versions {{2.4}} {{ge}}``
