# docker secret

> Beheer Docker swarm-secrets.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/secret/>.

- Maak een nieuw secret aan vanuit `stdin`:

`{{commando}} | docker secret create {{geheim_naam}} -`

- Maak een nieuw secret aan vanuit een bestand:

`docker secret create {{geheim_naam}} {{pad/naar/bestand}}`

- Toon alle secrets:

`docker secret ls`

- Toon gedetailleerde informatie over een of meer secrets in een leesbaar formaat:

`docker secret inspect --pretty {{geheim_naam1 geheim_naam2 ...}}`

- Verwijder een of meer secrets:

`docker secret rm {{geheim_naam1 geheim_naam2 ...}}`
