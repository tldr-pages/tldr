# docker buildx imagetools

> Werk met images in een registry, bijvoorbeeld door single-platform-images te combineren tot een multi-platform-image.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/imagetools>.

- Toon details van een image in een registry, inclusief de platformen:

`docker buildx imagetools inspect {{image:tag}}`

- Toon het ruwe JSON-manifest van een image:

`docker buildx imagetools inspect --raw {{image:tag}}`

- Toon het manifest van een image als JSON met een Go-template:

`docker buildx imagetools inspect --format "\{\{json .Manifest\}\}" {{image:tag}}`

- Maak een multi-platform-image van bestaande single-platform-images in een registry:

`docker buildx imagetools create {{[-t|--tag]}} {{image:tag}} {{image:tag_amd64}} {{image:tag_arm64}}`

- Kopieer een image naar een andere tag of registry zonder het op te halen:

`docker buildx imagetools create {{[-t|--tag]}} {{registry.example.com/image:tag}} {{image:tag}}`

- Toon het resulterende manifest zonder het te pushen:

`docker buildx imagetools create --dry-run {{[-t|--tag]}} {{image:tag}} {{bron_image1:tag bron_image2:tag ...}}`

- Voeg nieuwe bronnen toe aan een bestaande multi-platform-image:

`docker buildx imagetools create --append {{[-t|--tag]}} {{image:tag}} {{bron_image:tag}}`

- Maak een image met alleen specifieke platformen van een multi-platform-bronimage:

`docker buildx imagetools create {{[-p|--platform]}} {{linux/amd64,linux/arm64,...}} {{[-t|--tag]}} {{image:tag}} {{bron_image:tag}}`
