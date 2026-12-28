# lxc-ls

> Toon Linux-containers.
> Meer informatie: <https://linuxcontainers.org/lxc/manpages/man1/lxc-ls.1.html>.

- Toon alle containers:

`sudo lxc-ls`

- Toon actieve containers (inclusief bevroren en draaiende):

`sudo lxc-ls --active`

- Toon alleen bevroren containers:

`sudo lxc-ls --frozen`

- Toon alleen gestopte containers:

`sudo lxc-ls --stopped`

- Toon containers in een fraaie uitvoer met kolommen:

`sudo lxc-ls {{[-f|--fancy]}}`

- Toon de help:

`lxc-ls {{[-?|--help]}}`
