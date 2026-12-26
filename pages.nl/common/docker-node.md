# docker node

> Beheer Docker Swarm-nodes.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/node/>.

- Toon nodes in de swarm:

`docker node ls`

- Toon taken die op een of meer nodes draaien (standaard de huidige node):

`docker node ps {{node1 node2 node3 ...}}`

- Toon gedetailleerde informatie over een of meer nodes:

`docker node inspect {{node1 node2 node3 ...}}`

- Promoveer een of meer nodes tot manager in de swarm:

`docker node promote {{node1 node2 node3 ...}}`

- Degradeer een of meer nodes van manager in de swarm:

`docker node demote {{node1 node2 node3 ...}}`

- Verwijder een of meer nodes uit de swarm:

`docker node rm {{node1 node2 node3 ...}}`

- Werk metadata van een node bij, zoals beschikbaarheid, labels of rollen:

`docker node update --{{availability|role|label-add|...}} {{active|worker|...}} {{node1}}`
