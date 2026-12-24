# lxc-attach

> Koppel aan een container.
> Meer informatie: <https://linuxcontainers.org/lxc/getting-started/>.

- Koppel aan een container:

`sudo lxc-attach {{container_naam}}`

- Koppel aan een container zonder omgevingsvariabelen van de host door te geven:

`sudo lxc-attach {{container_naam}} --clear-env`

- Toon de help:

`lxc-attach {{[-?|--help]}}`
