# kubectl top

> Bekijk het resourceverbruik van nodes of pods.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_top/>.

- Toon het resourceverbruik van alle nodes:

`kubectl top {{[no|nodes]}}`

- Toon het resourceverbruik van een specifieke node:

`kubectl top {{[no|nodes]}} {{nodenaam}}`

- Toon het resourceverbruik van alle pods:

`kubectl top {{[po|pods]}}`

- Toon het resourceverbruik van een specifieke pod:

`kubectl top {{[po|pods]}} {{podnaam}}`

- Toon het resourceverbruik van alle pods in een namespace:

`kubectl top {{[po|pods]}} {{[-n|--namespace]}} {{namespacenaam}}`

- Toon het resourceverbruik van alle containers in een pod:

`kubectl top {{[po|pods]}} --containers`

- Toon het resourceverbruik van alle pods met het opgegeven label:

`kubectl top {{[po|pods]}} {{[-l|--selector]}} {{sleutel=waarde}}`
