# kubectl exec

> Voer een commando uit in een container.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_exec/>.

- Open Bash in een pod, standaard met de eerste container:

`kubectl exec {{podnaam}} {{[-it|--stdin --tty]}} -- bash`
