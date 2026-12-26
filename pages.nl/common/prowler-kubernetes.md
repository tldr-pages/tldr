# prowler kubernetes

> Beoordeel best practices voor de beveiliging en configuraties van Kubernetes-clusters.
> Zie ook: `prowler aws`, `prowler azure`, `prowler gcp`, `prowler m365`, `prowler github`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer de standaardcontroles uit met de standaardlocatie van de kubeconfig:

`prowler kubernetes`

- Geef een aangepast kubeconfig-bestand op om te scannen:

`prowler kubernetes --kubeconfig-file {{pad/naar/kubeconfig}}`

- Geef een specifieke Kubernetes-context op om te scannen:

`prowler kubernetes --context {{mijn-context}}`

- Scan alleen specifieke namespaces:

`prowler kubernetes --namespaces {{default}} {{kube-system}}`

- Voer controles uit voor geselecteerde Kubernetes-services:

`prowler kubernetes {{[-s|--services]}} {{ietcd|apiserver|...}}`

- Voer een specifieke Kubernetes-controle uit:

`prowler kubernetes {{[-c|--checks]}} {{etcd_encryption}}`

- Sluit specifieke controles of services uit:

`prowler kubernetes {{[-e|--excluded-checks]}} {{etcd_encryption}} --exclude-services {{ietcd|apiserver|...}}`
