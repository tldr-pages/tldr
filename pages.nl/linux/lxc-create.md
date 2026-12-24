# lxc-create

> Maak Linux-containers aan.
> Meer informatie: <https://linuxcontainers.org/lxc/getting-started/>.

- Maak interactief een container aan in `/var/lib/lxc/`:

`sudo lxc-create {{[-n|--name]}} {{container_naam}} {{[-t|--template]}} download`

- Maak een container aan in een doelmap:

`sudo lxc-create {{[-P|--lxcpath]}} /{{pad/naar/map}}/ {{[-n|--name]}} {{container_naam}} {{[-t|--template]}} download`

- Maak een container aan en geef opties door aan een template:

`sudo lxc-create {{[-n|--name]}} {{container_naam}} {{[-t|--template]}} download -- {{[-d|--dist]}} {{distributienaam}} {{[-r|--release]}} {{releaseversie}} {{[-a|--arch]}} {{architectuur}}`

- Toon de help:

`lxc-create {{[-?|--help]}}`
