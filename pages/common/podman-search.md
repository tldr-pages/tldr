# podman search

> Search registries for container images.
> More information: <https://docs.podman.io/en/latest/markdown/podman-search.1.html>.

- Search for images by name or keyword:

`podman search {{keyword}}`

- Limit the number of results per registry:

`podman search --limit {{number}} {{keyword}}`

- Search for official images only:

`podman search {{[-f|--filter]}} is-official=true {{keyword}}`

- Search for images with a minimum number of stars:

`podman search {{[-f|--filter]}} stars={{number}} {{keyword}}`

- Display the full description of each image, without truncating it:

`podman search --no-trunc {{keyword}}`

- Customize the output format:

`podman search --format "\{\{.Name\}\}: \{\{.Description\}\}" {{keyword}}`

- List the tags of an image in a specific registry:

`podman search --list-tags {{registry_host}}/{{image}}`

- Also show the stars, official and automated columns, as Docker does:

`podman search --compatible {{keyword}}`
