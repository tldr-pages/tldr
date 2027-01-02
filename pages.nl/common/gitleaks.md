# gitleaks

> Detecteer geheimen en API-sleutels die in Git-repositories zijn gelekt.
> Meer informatie: <https://github.com/gitleaks/gitleaks#usage>.

- Scan een externe repository:

`gitleaks detect --repo-url {{https://github.com/username/repository.git}}`

- Scan een lokale map:

`gitleaks detect {{[-s|--source]}} {{pad/naar/repository}}`

- Schrijf de scanresultaten naar een JSON-bestand:

`gitleaks detect {{[-s|--source]}} {{pad/naar/repository}} --report {{pad/naar/rapport.json}}`

- Gebruik een eigen regelbestand:

`gitleaks detect {{[-s|--source]}} {{pad/naar/repository}} --config-path {{pad/naar/config.toml}}`

- Begin met scannen vanaf een specifieke commit:

`gitleaks detect {{[-s|--source]}} {{pad/naar/repository}} --log-opts {{--since=commit_id}}`

- Scan niet-gecommitte wijzigingen voordat je commit:

`gitleaks protect --staged`

- Toon uitgebreide uitvoer die aangeeft welke delen tijdens de scan als lek zijn geïdentificeerd:

`gitleaks protect --staged --verbose`
