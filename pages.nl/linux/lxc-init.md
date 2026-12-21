# lxc init

> Maak LXD-instanties aan van images zonder ze te starten.
> Meer informatie: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/init/>.

- Maak een container aan van een image zonder deze te starten:

`lxc init {{ubuntu:24.04}} {{instantie_naam}}`

- Maak een container aan met configuratie uit een YAML-bestand:

`lxc init {{ubuntu:24.04}} {{instantie_naam}} < {{pad/naar/config.yaml}}`

- Maak een virtuele machine aan:

`lxc init {{ubuntu:24.04}} {{instantie_naam}} --vm`

- Maak een container aan met specifieke profielen:

`lxc init {{ubuntu:24.04}} {{instantie_naam}} {{[-p|--profile]}} {{profiel1}} {{[-p|--profile]}} {{profiel2}}`

- Maak een virtuele machine aan met een aantal vCPU's en hoeveelheid geheugen:

`lxc init {{ubuntu:24.04}} {{instantie_naam}} --vm {{[-c|--config]}} limits.cpu={{4}} {{[-c|--config]}} limits.memory={{4GiB}}`
