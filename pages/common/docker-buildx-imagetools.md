# docker buildx imagetools

> Work on images in a registry, such as combining single-platform images into a multi-platform one.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/imagetools>.

- Show details of an image in a registry, including its platforms:

`docker buildx imagetools inspect {{image:tag}}`

- Show the raw JSON manifest of an image:

`docker buildx imagetools inspect --raw {{image:tag}}`

- Show the manifest of an image as JSON using a Go template:

`docker buildx imagetools inspect --format "\{\{json .Manifest\}\}" {{image:tag}}`

- Create a multi-platform image from existing single-platform images in a registry:

`docker buildx imagetools create {{[-t|--tag]}} {{image:tag}} {{image:tag_amd64}} {{image:tag_arm64}}`

- Copy an image to another tag or registry without pulling it:

`docker buildx imagetools create {{[-t|--tag]}} {{registry.example.com/image:tag}} {{image:tag}}`

- Show the resulting manifest without pushing it:

`docker buildx imagetools create --dry-run {{[-t|--tag]}} {{image:tag}} {{source_image1:tag source_image2:tag ...}}`

- Append new sources to an existing multi-platform image:

`docker buildx imagetools create --append {{[-t|--tag]}} {{image:tag}} {{source_image:tag}}`

- Create an image with only specific platforms of a multi-platform source image:

`docker buildx imagetools create {{[-p|--platform]}} {{linux/amd64,linux/arm64,...}} {{[-t|--tag]}} {{image:tag}} {{source_image:tag}}`
