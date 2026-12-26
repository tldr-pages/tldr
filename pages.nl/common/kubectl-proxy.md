# kubectl proxy

> Maak een proxyserver of gateway op applicatieniveau tussen localhost en de Kubernetes API-server.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_proxy/>.

- Start een proxy met de standaardinstellingen op poort 8001 en luister op localhost:

`kubectl proxy`

- Proxy een deel van de Kubernetes API en serveer tegelijk statische bestanden uit een lokale map:

`kubectl proxy {{[-w|--www]}} {{pad/naar/statische_map}} {{[-P|--www-prefix]}} {{/statische_prefix/}} --api-prefix {{/api_deelverzameling/}}`

- Proxy de volledige Kubernetes API onder een eigen prefix:

`kubectl proxy --api-prefix {{/eigen_prefix/}}`

- Serveer de Kubernetes API op een specifieke poort en serveer tegelijk statische inhoud:

`kubectl proxy {{[-p|--port]}} {{poort}} {{[-w|--www]}} {{pad/naar/statische_map}}`

- Start een proxy op een willekeurige lokale poort en toon de gekozen poort op `stdout`:

`kubectl proxy {{[-p|--port]}} 0`

- Start de proxy op een Unix-domeinsocket in plaats van een TCP-poort:

`kubectl proxy {{[-u|--unix-socket]}} {{pad/naar/socket}}`

- Accepteer verbindingen van externe hosts door op alle interfaces te luisteren (wees voorzichtig bij het openbaar maken van de proxy):

`kubectl proxy --address 0.0.0.0 --accept-hosts '.*'`

- Sta alleen geselecteerde API-paden toe en weiger gevoelige endpoints:

`kubectl proxy --accept-paths '^/api/v1/namespaces/default/.*' --reject-paths '^/api/.*/pods/.*/exec'`
