# lxc-autostart

> Start, stop, reboot, or kill containers configured with `lxc.start.auto`.
> More information: <https://linuxcontainers.org/lxc/manpages/man1/lxc-autostart.1.html>.

- Start ungrouped containers with autostart enabled:

`sudo lxc-autostart`

- Start all containers with `lxc.start.auto` set (ignoring groups):

`sudo lxc-autostart {{[-a|--all]}}`

- List containers that would be affected along with their start delays:

`sudo lxc-autostart {{[-L|--list]}}`

- Cleanly shut down all auto-started containers with a timeout in seconds:

`sudo lxc-autostart {{[-a|--all]}} {{[-s|--shutdown]}} {{[-t|--timeout]}} {{30}}`

- Reboot containers belonging to specific comma-separated groups:

`sudo lxc-autostart {{[-r|--reboot]}} {{[-g|--groups]}} {{group1,group2}}`

- Kill all tasks in all containers on the system, ignoring `lxc.start.auto`:

`sudo lxc-autostart {{[-a|--all]}} {{[-A|--ignore-auto]}} {{[-k|--kill]}}`
