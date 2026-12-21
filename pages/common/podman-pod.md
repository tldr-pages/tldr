# podman-pod

> Manage groups of containers (pods) with Podman.
> See also: `podman`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-pod.1.html>.

- Create a new empty pod:

`podman pod create --name {{pod_name}}`

- Create a pod with published ports:

`podman pod create --name {{pod_name}} --publish {{8080:80}} --publish {{8443:443}}`

- List pods:

`podman pod ps`

- Start or stop all containers in a pod:

`podman pod {{start|stop}} {{pod_name}}`

- Show the pod's details as JSON:

`podman pod inspect --format json {{pod_name}}`

- Remove a pod and its containers:

`podman pod rm --force {{pod_name}}`
