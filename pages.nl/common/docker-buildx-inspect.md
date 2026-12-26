# docker buildx inspect

> Inspecteer de huidige of een opgegeven builder-instantie.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/inspect>.

- Toon informatie over de huidige builder-instantie:

`docker buildx inspect`

- Inspecteer een specifieke builder-instantie op naam:

`docker buildx inspect {{buildernaam}}`

- Zorg ervoor dat de builder draait voordat deze wordt geïnspecteerd:

`docker buildx inspect --bootstrap`

- Overschrijf de standaard timeout voor het laden van de builderstatus (standaard: 20 seconden):

`docker buildx inspect --timeout {{seconden}}`
