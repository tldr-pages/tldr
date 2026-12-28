# psexec.py

> Ejecuta comandos en un equipo remoto con Windows mediante `RemComSvc`, lo que ofrece una funcionalidad similar a la de PsExec.
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Inicia un shell interactivo en un objetivo remoto:

`psexec.py {{dominio}}/{{nombre de usuario}}:{{contraseña}}@{{destino}}`

- Ejecuta un comando específico en un objetivo remoto:

`psexec.py {{dominio}}/{{nombre de usuario}}:{{contraseña}}@{{objetivo}} {{comando}}`

- Copia el nombre del archivo para su ejecución posterior; los argumentos se pasan en el comando:

`psexec.py -c {{nombre_archivo}} {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}} {{comando}}`

- Ejecuta un comando desde una ruta específica en un objetivo remoto:

`psexec.py -path "{{ruta\a\directorio_remoto}}" {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}} {{comando}}`

- Autentica mediante la autenticación pass-the-hash en lugar de una contraseña:

`psexec.py -hashes {{LM_Hash}}:{{NT_Hash}} {{dominio}}/{{nombre_de_usuario}}@{{destino}}`

- Utiliza la autenticación Kerberos para el destino:

`psexec.py -k -no-pass {{dominio}}/{{nombre_de_usuario}}@{{destino}}`

- Especifica la dirección IP del controlador de dominio:

`psexec.py -dc-ip {{ip_del_controlador_de_dominio}} {{dominio}}/{{usuario}}:{{contraseña}}@{{destino}}`
