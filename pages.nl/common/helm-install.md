# helm install

> Installeer een helm-chart.
> Meer informatie: <https://helm.sh/docs/intro/using_helm/#helm-install-installing-a-package>.

- Installeer een helm-chart:

`helm install {{naam}} {{repositorynaam}}/{{chartnaam}}`

- Installeer een helm-chart vanuit een uitgepakte chartmap:

`helm install {{naam}} {{pad/naar/bronmap}}`

- Installeer een helm-chart vanaf een URL:

`helm install {{pakketnaam}} {{https://example.com/charts/packagename-1.2.3.tgz}}`

- Installeer een helm-chart en genereer een naam:

`helm install {{repositorynaam}}/{{chartnaam}} {{[-g|--generate-name]}}`

- Simuleer een installatie zonder deze echt uit te voeren:

`helm install {{naam}} {{repositorynaam}}/{{chartnaam}} --dry-run`

- Installeer een helm-chart met eigen waarden:

`helm install {{naam}} {{repositorynaam}}/{{chartnaam}} --set {{parameter1}}={{waarde1}},{{parameter2}}={{waarde2}}`

- Installeer een helm-chart met een eigen waardenbestand:

`helm install {{naam}} {{repositorynaam}}/{{chartnaam}} {{[-f|--values]}} {{pad/naar/values.yaml}}`
