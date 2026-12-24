# helm upgrade

> Upgrade een helm-release naar een nieuwe versie van een chart of met nieuwe configuratie.
> Meer informatie: <https://helm.sh/docs/helm/helm_upgrade/>.

- Upgrade een release naar de nieuwste versie van een chart:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}}`

- Upgrade een release vanuit een uitgepakte chartmap:

`helm upgrade {{releasenaam}} {{pad/naar/bronmap}}`

- Upgrade een release, of installeer deze als deze nog niet bestaat:

`helm upgrade {{[-i|--install]}} {{releasenaam}} {{repositorynaam}}/{{chartnaam}}`

- Upgrade een release naar een specifieke chartversie:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}} --version {{chartversie}}`

- Upgrade een release in een specifieke namespace:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}} {{[-n|--namespace]}} {{namespace}}`

- Upgrade een release met eigen waarden:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}} --set {{parameter1}}={{waarde1}},{{parameter2}}={{waarde2}}`

- Upgrade een release met een eigen waardenbestand:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}} {{[-f|--values]}} {{pad/naar/values.yaml}}`

- Simuleer een upgrade zonder deze echt uit te voeren:

`helm upgrade {{releasenaam}} {{repositorynaam}}/{{chartnaam}} --dry-run`
