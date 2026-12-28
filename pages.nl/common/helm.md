# helm

> Een pakketbeheerder voor Kubernetes.
> Sommige subcommando's, zoals `install`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://helm.sh/docs/helm/>.

- Maak een helm-chart aan:

`helm create {{chartnaam}}`

- Voeg een nieuwe helm-repository toe:

`helm repo add {{repositorynaam}}`

- Toon helm-repositories:

`helm repo {{[ls|list]}}`

- Werk helm-repositories bij:

`helm repo {{[up|update]}}`

- Verwijder een helm-repository:

`helm repo {{[rm|remove]}} {{repositorynaam}}`

- Installeer een helm-chart:

`helm install {{naam}} {{repositorynaam}}/{{chartnaam}}`

- Download een helm-chart als `.tar`-archief:

`helm get {{chart_releasenaam}}`

- Werk helm-afhankelijkheden bij:

`helm {{[dep|dependency]}} {{[up|update]}}`
