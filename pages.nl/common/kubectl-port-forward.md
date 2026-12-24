# kubectl port-forward

> Stuur een of meer lokale poorten door naar een pod.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/>.

- Stuur lokale poorten 5000 en 6000 door naar de podpoorten 5000 en 6000:

`kubectl port-forward {{[po|pods]}}/{{podnaam}} 5000 6000`

- Stuur een willekeurige lokale poort door naar podpoort 5000:

`kubectl port-forward {{[po|pods]}}/{{podnaam}} :5000`

- Stuur lokale poorten 5000 en 6000 door naar de deploymentpoorten 5000 en 6000:

`kubectl port-forward {{[deploy|deployment]}}/{{deploymentnaam}} 5000 6000`

- Stuur lokale poort 8443 door naar de servicepoort met de naam https:

`kubectl port-forward {{[svc|service]}}/{{servicenaam}} 8443:https`

- Stuur poort 8888 op alle adressen door naar podpoort 5000:

`kubectl port-forward {{[po|pods]}}/{{podnaam}} 8888:5000 --address 0.0.0.0`

- Stuur poort 8888 op localhost en een geselecteerd IP-adres door naar podpoort 5000:

`kubectl port-forward {{[po|pods]}}/{{podnaam}} 8888:5000 --address localhost,{{10.19.21.23}}`
