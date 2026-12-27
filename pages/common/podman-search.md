# podman search

> Search registries for container images.
> More information: <https://docs.podman.io/en/latest/markdown/podman-search.1.html>.

- Search for images by name or keyword:

`podman search {{keyword}}`

- Limit the number of results per registry:

`podman search --limit {{number}} {{keyword}}`

- Search Docker Hub for official images only:

`podman search {{[-f|--filter]}} is-official=true docker.io/{{keyword}}`

- Search Docker Hub for images with a minimum number of stars:

`podman search {{[-f|--filter]}} stars={{number}} docker.io/{{keyword}}`

- Display the full description of each image, without truncating it:

`podman search --no-trunc {{keyword}}`

- Customize the output format:

`podman search --format "\{\{.Name\}\}: \{\{.Description\}\}" {{keyword}}`

- List the tags of an image in a specific registry (default: 25):

`podman search --list-tags {{registry_host}}/{{image}}`

- Also show the `STARS`, `OFFICIAL`, and `AUTOMATED` columns:

`podman search --compatible {{keyword}}`
