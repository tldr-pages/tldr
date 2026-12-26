# lxc network

> Beheer netwerken voor LXD-containers.
> Meer informatie: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/network/>.

- Toon alle beschikbare netwerken:

`lxc network list`

- Toon de configuratie van een specifiek netwerk:

`lxc network show {{netwerk_naam}}`

- Voeg een draaiende instantie toe aan een specifiek netwerk:

`lxc network attach {{netwerk_naam}} {{container_naam}}`

- Maak een nieuw beheerd netwerk aan:

`lxc network create {{netwerk_naam}}`

- Stel een bridge-interface van een specifiek netwerk in:

`lxc network set {{netwerk_naam}} bridge.external_interfaces {{eth0}}`

- Schakel NAT uit voor een specifiek netwerk:

`lxc network set {{netwerk_naam}} ipv{{4}}.nat false`
