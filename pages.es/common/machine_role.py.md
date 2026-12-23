# machine_role.py

> Determina la función de un equipo Windows remoto (por ejemplo, controlador de dominio, servidor miembro o estación de trabajo).
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Determina la función de un equipo utilizando un nombre de usuario y una contraseña:

`machine_role.py {{dominio}}/{{usuario}}:{{contraseña}}@{{objetivo}}`

- Determina la función mediante autenticación pass-the-hash:

`machine_role.py -hashes {{LM_Hash}}:{{NT_Hash}} {{dominio}}/{{usuario}}@{{objetivo}}`

- Determina el rol sin solicitar una contraseña (por ejemplo, utilizando una sesión existente):

`machine_role.py -no-pass {{dominio}}/{{usuario}}@{{objetivo}}`

- Determina el rol mediante autenticación Kerberos:

`machine_role.py -k {{dominio}}/{{usuario}}@{{objetivo}}`

- Especifica la dirección IP del controlador de dominio:

`machine_role.py -dc-ip {{direccion_ip}} {{dominio}}/{{usuario}}:{{contraseña}}@{{objetivo}}`
