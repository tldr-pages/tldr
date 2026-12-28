# rdp_check.py

> Comprueba si una cuenta es válida en el host de destino utilizando el protocolo RDP (sin iniciar sesión completa, solo comprobación de autenticación).
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Comprueba si las credenciales son válidas en un destino (se solicita la contraseña si se omite):

`rdp_check.py {{dominio}}/{{nombre de usuario}}@{{objetivo}}`

- Comprueba las credenciales utilizando hash NTLM:

`rdp_check.py -hashes {{LM_Hash}}:{{NT_Hash}} {{dominio}}/{{nombre de usuario}}@{{objetivo}}`

- Comprueba las credenciales con la contraseña explícita:

`rdp_check.py {{dominio}}/{{nombre de usuario}}:{{contraseña}}@{{objetivo}}`

- Comprueba las credenciales de una cuenta local en el objetivo (sin dominio):

`rdp_check.py {{nombre de usuario}}:{{contraseña}}@{{objetivo}}`
