# glab config

> Beheer configuratie-instellingen voor de GitLab CLI.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/config/_index.md>.

- Toon de waarde van een specifieke configuratiesleutel:

`glab config get {{sleutel}}`

- Open het globale configuratiebestand in de standaardtekstverwerker:

`glab config edit`

- Toon de waarde van een configuratiesleutel voor een specifieke host:

`glab config get {{sleutel}} --host {{host}}`

- Stel een configuratiesleutel in de configuratie van de huidige repository in:

`glab config set {{sleutel}} "{{waarde}}"`

- Stel een configuratiesleutel globaal in:

`glab config set {{sleutel}} "{{waarde}}" {{[-g|--global]}}`

- Stel een configuratiesleutel in voor een specifieke host:

`glab config set {{sleutel}} "{{waarde}}" --host {{host}}`

- Open het lokale configuratiebestand in de standaardtekstverwerker:

`glab config edit {{[-l|--local]}}`

- Toon het pad naar het globale configuratiebestand:

`glab config path`
