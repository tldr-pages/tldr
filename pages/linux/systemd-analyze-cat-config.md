# systemd-analyze cat-config

> Display the contents of a `systemd` configuration file along with all its drop-in snippets.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#cat-config>.

- Show the contents of a configuration file and its drop-ins by relative name:

`systemd-analyze cat-config {{systemd/journald.conf}}`

- Show the contents of a configuration file and its drop-ins by absolute path:

`systemd-analyze cat-config {{/etc/systemd/system.conf}}`

- Show multiple configuration files and their drop-ins:

`systemd-analyze cat-config {{systemd/logind.conf}} {{systemd/sleep.conf}}`

- Display the output without using a pager:

`systemd-analyze cat-config --no-pager {{systemd/resolved.conf}}`
