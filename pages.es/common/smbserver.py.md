# smbserver.py

> Aloja recursos compartidos SMB.
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Configura un recurso compartido SMB básico:

`smbserver.py {{nombre_recurso_compartido}} {{ruta/a/compartido}}`

- Configurar un recurso compartido con un comentario personalizado:

`smbserver.py -comment {{mi_recurso_compartido}} {{nombre_recurso_compartido}} {{ruta/a/recurso_compartido}}`

- Configurar un recurso compartido con autenticación mediante nombre de usuario y contraseña:

`smbserver.py -username {{usuario}} -password {{contraseña}} {{nombre_recurso_compartido}} {{ruta/a/recurso_compartido}}`

- Configurar un recurso compartido con autenticación mediante hash NTLM:

`smbserver.py -hashes {{LMHASH}}:{{NTHASH}} {{nombre_del_recurso_compartido}} {{ruta/al/recurso_compartido}}`

- Configura un recurso compartido en una interfaz específica:

`smbserver.py {{[-ip|--interface-address]}} {{dirección_ip_de_la_interfaz}} {{nombre_del_recurso_compartido}} {{ruta/al/recurso_compartido}}`

- Configura un recurso compartido en un puerto SMB no estándar:

`smbserver.py -port {{puerto}} {{nombre_recurso_compartido}} {{ruta/a/recurso_compartido}}`

- Configura un recurso compartido con soporte para SMB2:

`smbserver.py -smb2support {{nombre_recurso_compartido}} {{ruta/a/recurso_compartido}}`

- Configura un recurso compartido y registra los comandos en un archivo de salida:

`smbserver.py -outputfile {{ruta/al/archivo_de_salida}} {{nombre_del_recurso_compartido}} {{ruta/al/recurso_compartido}}`
