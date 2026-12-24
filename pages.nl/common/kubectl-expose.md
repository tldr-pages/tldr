# kubectl expose

> Maak een resource beschikbaar als nieuwe Kubernetes-service.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_expose/>.

- Maak een service voor een resource aan die van containerpoort naar nodepoort wordt aangeboden:

`kubectl expose {{resourcetype}} {{resourcenaam}} --port {{node_poort}} --target-port {{container_poort}}`

- Maak een service aan voor een resource die door een bestand wordt geïdentificeerd:

`kubectl expose {{[-f|--filename]}} {{pad/naar/bestand.yml}} --port {{node_poort}} --target-port {{container_poort}}`

- Maak een service met een naam aan, die op een nodepoort wordt aangeboden die gelijk is aan de containerpoort:

`kubectl expose {{resourcetype}} {{resourcenaam}} --port {{node_poort}} --name {{servicenaam}}`
