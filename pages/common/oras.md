# oras

> Push, pull and manage OCI artifacts in container registries.
> More information: <https://oras.land/cli_reference/>.

- Push a file to a registry as an OCI artifact:

`oras push {{registry.example.com/repository:tag}} {{path/to/file.txt}}`

- Push a file with a specific media type:

`oras push --artifact-type {{application/vnd.example.type}} {{registry.example.com/repository:tag}} {{path/to/file.txt}}`

- Pull all files from an OCI artifact:

`oras pull {{registry.example.com/repository:tag}}`

- Fetch and display an artifact's manifest:

`oras manifest fetch --pretty {{registry.example.com/repository:tag}}`

- Tag an existing artifact:

`oras tag {{registry.example.com/repository:1.0}} {{1.1}}`

- Copy an artifact between two repositories:

`oras copy {{registry.example.com/repository:tag}} {{other-registry.example.com/repository:tag}}`

- List the referrers of an artifact:

`oras discover {{registry.example.com/repository:tag}}`

- Log in to a registry:

`oras login {{registry.example.com}}`
