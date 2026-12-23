# kubectl api-resources

> Toon de ondersteunde API-resources op de server.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_api-resources/>.

- Toon de ondersteunde API-resources:

`kubectl api-resources`

- Toon de ondersteunde API-resources met meer informatie:

`kubectl api-resources {{[-o|--output]}} wide`

- Toon de ondersteunde API-resources gesorteerd op een kolom:

`kubectl api-resources --sort-by {{naam}}`

- Toon de ondersteunde resources met namespace:

`kubectl api-resources --namespaced`

- Toon de ondersteunde resources zonder namespace:

`kubectl api-resources --namespaced=false`

- Toon de ondersteunde API-resources met een specifieke API-groep:

`kubectl api-resources --api-group {{api_group}}`
