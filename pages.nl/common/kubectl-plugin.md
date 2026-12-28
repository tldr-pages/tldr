# kubectl plugin

> Beheer kubectl-plugins die de functionaliteit van het commando uitbreiden.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_plugin/>.

- Toon alle beschikbare plugins in het systeem-`$PATH`:

`kubectl plugin list`

- Toon alleen de uitvoerbare namen van beschikbare plugins zonder volledige paden:

`kubectl plugin list --name-only`

- Toon de help:

`kubectl plugin {{[-h|--help]}}`
