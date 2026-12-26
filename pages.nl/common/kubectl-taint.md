# kubectl taint

> Werk de taints op nodes bij.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_taint/>.

- Pas een taint toe op een node:

`kubectl taint {{[no|nodes]}} {{nodenaam}} {{label_sleutel}}={{label_waarde}}:{{effect}}`

- Verwijder een taint van een node:

`kubectl taint {{[no|nodes]}} {{nodenaam}} {{label_sleutel}}:{{effect}}-`

- Verwijder alle taints van een node:

`kubectl taint {{[no|nodes]}} {{nodenaam}} {{label_sleutel}}-`
