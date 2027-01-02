# atuin

> Guarda el historial de tu shell en una base de datos consultable.
> Opcionalmente, sincroniza tu historial cifrado entre máquinas.
> Más información: <https://docs.atuin.sh/>.

- Instala atuin en tu shell:

`eval "$(atuin init {{bash|zsh|fish}})"`

- Importa el historial desde el archivo de historial predeterminado de la shell:

`atuin import auto`

- Busca un comando específico en el historial de la shell:

`atuin search {{command}}`

- Registra una cuenta en el servidor de sincronización predeterminado con el nombre de usuario, el correo electrónico y la contraseña especificados:

`atuin register {{[-u|--username]}} {{username}} {{[-e|--email]}} {{email}} {{[-p|--password]}} {{password}}`

- Inicia sesión en el servidor de sincronización predeterminado:

`atuin login {{[-u|--username]}} {{username}} {{[-p|--password]}} {{password}}`

- Sincroniza el historial con el servidor de sincronización:

`atuin sync`
