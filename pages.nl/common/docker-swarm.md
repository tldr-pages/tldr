# docker swarm

> Een tool voor containerorkestratie.
> Meer informatie: <https://docs.docker.com/engine/swarm/>.

- Initialiseer een swarm-cluster:

`docker swarm init`

- Toon het token om als manager of worker deel te nemen:

`docker swarm join-token {{worker|manager}}`

- Voeg een nieuwe node toe aan het cluster:

`docker swarm join --token {{token}} {{manager_node_url:2377}}`

- Verwijder een worker uit de swarm (uitvoeren binnen de worker-node):

`docker swarm leave`

- Toon het huidige CA-certificaat in PEM-formaat:

`docker swarm ca`

- Roteer het huidige CA-certificaat en toon het nieuwe certificaat:

`docker swarm ca --rotate`

- Wijzig de geldigheidsduur van nodecertificaten:

`docker swarm update --cert-expiry {{uren}}h{{minuten}}m{{seconden}}s`
