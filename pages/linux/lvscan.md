# lvscan

> Scan (list) all logical volumes in the system.
> Part of the LVM (Logical Volume Manager) suite.
> More information: <https://manned.org/lvscan>.

- List all logical volumes:

`sudo lvscan`

- List logical volumes, including internal ones such as mirror components:

`sudo lvscan {{[-a|--all]}}`

- Display logical volumes in JSON format:

`sudo lvscan --reportformat json`
