# kubectl events

> Toon resource-events.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_events/>.

- Toon events in de standaard-namespace:

`kubectl events`

- Toon events in alle namespaces:

`kubectl events {{[-A|--all-namespaces]}}`

- Volg events in een specifieke namespace:

`kubectl events {{[-w|--watch]}} {{[-n|--namespace]}} {{namespace}}`

- Toon events voor een pod in een specifieke namespace:

`kubectl events --for {{pod}}/{{podnaam}} {{[-n|--namespace]}} {{namespace}}`

- Toon events voor een resource in een specifieke namespace:

`kubectl events --for {{resource}}/{{resourcenaam}} {{[-n|--namespace]}} {{namespace}}`

- Toon events van het type `Warning` of `Normal`:

`kubectl events --types Warning,Normal`

- Toon events in YAML-formaat:

`kubectl events {{[-o|--output]}} yaml`
