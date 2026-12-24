# lxc-start

> Start een container.
> Meer informatie: <https://linuxcontainers.org/lxc/getting-started/>.

- Start de lxc-service:

`systemctl start lxc-net`

- Start een container:

`sudo lxc-start {{container_naam}}`

- Start een container op de voorgrond:

`sudo lxc-start {{container_naam}} {{[-F|--foreground]}}`

- Sluit een container op de voorgrond af (voer dit uit in een aparte terminal):

`sudo lxc-stop {{container_naam}}`

- Schrijf debuglogs naar een bestand:

`sudo lxc-start {{container_naam}} {{[-l|--logpriority]}} DEBUG {{[-o|--logfile]}} {{pad/naar/logbestand}}`

- Toon de help:

`lxc-start {{[-?|--help]}}`
