# glab ci

> Beheer GitLab CI/CD-pipelines en -jobs.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/ci/_index.md>.

- Volg de status van de nieuwste pipeline op de huidige branch in realtime:

`glab ci status {{[-l|--live]}}`

- Toon pipelines met een specifieke status:

`glab ci list {{[-s|--status]}} {{failed|running|success|...}}`

- Valideer het bestand `.gitlab-ci.yml` in de huidige map:

`glab ci lint`

- Toon de volledig samengevoegde CI/CD-configuratie met alle `include`-directives opgelost:

`glab ci config compile`

- Voer een nieuwe pipeline uit op een specifieke branch met een CI/CD-variabele:

`glab ci run {{[-b|--branch]}} {{branch_naam}} --variables {{sleutel}}:{{waarde}}`

- Toon het log van een specifieke job in realtime:

`glab ci trace {{job_id|job_name}}`

- Probeer een specifieke job opnieuw:

`glab ci retry {{job_id|job_name}}`

- Bekijk, start, probeer opnieuw en annuleer interactief de jobs van de nieuwste pipeline op de huidige branch:

`glab ci view`
