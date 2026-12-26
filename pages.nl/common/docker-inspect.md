# docker inspect

> Geef laag-niveau-informatie over Docker-objecten.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/inspect/>.

- Toon informatie over een container, image of volume met een naam of ID:

`docker inspect {{container|image|id}}`

- Toon het IP-adres van een container:

`docker inspect {{[-f|--format]}} '\{\{range.NetworkSettings.Networks\}\}\{\{.IPAddress\}\}\{\{end\}\}' {{container}}`

- Toon het pad naar het logbestand van de container:

`docker inspect {{[-f|--format]}} '\{\{.LogPath\}\}' {{container}}`

- Toon de imagenaam van de container:

`docker inspect {{[-f|--format]}} '\{\{.Config.Image\}\}' {{container}}`

- Toon de configuratie-informatie als JSON:

`docker inspect {{[-f|--format]}} '\{\{json .Config\}\}' {{container}}`

- Toon alle poortbindingen:

`docker inspect {{[-f|--format]}} '\{\{range $p, $conf := .NetworkSettings.Ports\}\} \{\{$p\}\} -> \{\{(index $conf 0).HostPort\}\} \{\{end\}\}' {{container}}`

- Toon de help:

`docker inspect`
