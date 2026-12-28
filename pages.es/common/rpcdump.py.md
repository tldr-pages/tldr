# rpcdump.py

> Extrae información de los puntos finales RPC remotos mediante el Endpoint Mapper.
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Extrae los puntos finales RPC utilizando nombre de usuario y contraseña:

`rpcdump.py {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{objetivo}}`

- Obtiene los puntos finales RPC utilizando hash NTLM:

`rpcdump.py -hashes {{LMHASH}}:{{NTHASH}} {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{objetivo}}`

- Especifica una dirección IP de destino de forma explícita (útil si el nombre del destino es un nombre NetBIOS):

`rpcdump.py -target-ip {{objetivo_ip}} {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{destino}}`

- Se conecta a un puerto específico (el valor predeterminado es 135 para el mapeador de puntos finales RPC):

`rpcdump.py -port {{número_de_puerto}} {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{destino}}`

- Activa la salida de depuración:

`rpcdump.py -debug {{dominio}}/{{nombre_de_usuario}}:{{contraseña}}@{{destino}}`
