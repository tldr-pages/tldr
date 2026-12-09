# smbclient.py

> Interactúa con servidores SMB.
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Se conecta a un servidor SMB con nombre de usuario y contraseña:

`smbclient.py {{dominio}}/{{nombre de usuario}}:{{contraseña}}@{{destino}}`

- Se conecta utilizando hash NTLM para la autenticación:

`smbclient.py -hashes {{LM_HASH}}:{{NT_HASH}} {{dominio}}/{{nombre_de_usuario}}@{{destino}}`

- Se conecta mediante autenticación Kerberos:

`smbclient.py -k {{dominio}}/{{nombre_de_usuario}}@{{destino}}`

- Se conecta especificando la IP de un controlador de dominio:

`smbclient.py -dc-ip {{ip_controlador_de_dominio}} {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{destino}}`

- Se conecta a una dirección IP de destino específica en lugar de a un nombre NetBIOS:

`smbclient.py -target-ip {{destino_ip}} {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}}`

- Se conecta a un puerto SMB no estándar:

`smbclient.py -port {{puerto}} {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}}`

- Ejecuta comandos desde un archivo de entrada en el shell SMB:

`smbclient.py -inputfile {{ruta/al/archivo_de_entrada}} {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{destino}}`

- Registra los comandos del cliente SMB en un archivo de salida:

`smbclient.py -outputfile {{ruta/a/archivo_salida}} {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}}`
