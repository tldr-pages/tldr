# elasticsearch-node

> Beheer laagniveau-bewerkingen van Elasticsearch-nodes, zoals afsluiten, herbestemmen of het bekijken van informatie.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/node-tool>.

- Toon informatie over de huidige node:

`elasticsearch-node info`

- Bereid de node voor op een volledige clusterherstart (bijv. na een upgrade):

`elasticsearch-node unsafe-bootstrap`

- Herbestem een node voor een andere rol (bijv. van master naar datanode):

`elasticsearch-node repurpose`

- Toon de rollen die aan de node zijn toegewezen:

`elasticsearch-node roles`

- Toon de geïnstalleerde JVM-versie, het Elasticsearch-homepad en andere diagnostische informatie:

`elasticsearch-node diagnostics`

- Toon help:

`elasticsearch-node {{[-h|--help]}}`
