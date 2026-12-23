# kubectl patch

> Patch Kubernetes-resources met nieuwe waarden.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_patch/>.

- Patch een secret gedeeltelijk met een strategic-merge-JSON-patch om de finalizer te verwijderen:

`kubectl patch secrets {{secretnaam}} {{[-p|--patch]}} '{"metadata":{"finalizers": []\}\}' --type merge`

- Patch een secret gedeeltelijk met een strategic-merge-YAML-patch om de finalizer te verwijderen:

`kubectl patch secrets {{secretnaam}} {{[-p|--patch]}} $'metadata:\n finalizers: []' --type merge`

- Patch een container van een pod gedeeltelijk met een JSON-patch met positionele arrays:

`kubectl patch {{[po|pods]}} {{podnaam}} --type 'json' {{[-p|--patch]}} '[{"op": "replace", "path": "/spec/containers/0/image", "value":"{{nieuwe_imagewaarde}}"}]'`

- Werk de replica's van een deployment bij via de scale-subresource met een strategic-merge-JSON-patch:

`kubectl patch {{[deploy|deployments]}} {{deploymentnaam}} --subresource 'scale' --type 'merge' {{[-p|--patch]}} '{"spec":{"replicas":{{aantal_replicas}}\}\}'`
