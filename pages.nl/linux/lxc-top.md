# lxc-top

> Toon het resourcegebruik van LXC-containers.
> Meer informatie: <https://linuxcontainers.org/lxc/manpages/man1/lxc-top.1.html>.

- Start `lxc-top`:

`lxc-top`

- Pas het verversingsinterval aan:

`lxc-top {{[-d|--delay]}} {{5}}`

- Sorteer op [n]aam, [c]pu-gebruik, [b]lok-I/O, geheu[m]en of [k]ernelgeheugen:

`lxc-top {{[-s|--sort]}} {{n|c|b|m|k}}`
