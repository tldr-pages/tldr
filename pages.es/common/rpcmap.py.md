# rpcmap.py

> Busca interfaces MSRPC en escucha utilizando un enlace de cadena (por ejemplo, `ncacn_ip_tcp:host[port]`).
> Forma parte del conjunto de herramientas Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Se conecta a una interfaz MSRPC utilizando una cadena de enlace (por ejemplo, `ncacn_ip_tcp:host[port]`):

`rpcmap.py {{cadena_de_enlace}}`

- Realiza un ataque de fuerza bruta a los UUID incluso si la interfaz MGMT está disponible:

`rpcmap.py -brute-uuids {{cadena_de_enlace}}`

- Realiza un ataque de fuerza bruta sobre los números de operación (opnums) de los UUID detectados:

`rpcmap.py -brute-opnums {{cadena_de_enlace}}`

- Realiza un ataque de fuerza bruta sobre las versiones principales de los UUID encontrados:

`rpcmap.py -brute-versions {{cadena_de_enlace}}`

- Especifica manualmente una dirección IP de destino:

`rpcmap.py -target-ip {{ip_dirección}} {{cadena_de_enlace}}`

- Autentica en la interfaz RPC con nombre de usuario y contraseña:

`rpcmap.py -auth-rpc {{dominio}}/{{usuario}}:{{contraseña}} {{cadena_de_enlace}}`

- Autentica utilizando hash NTLM para RPC:

`rpcmap.py -hashes-rpc {{LMHASH:NTHASH}} {{cadena_de_enlace}}`

- Habilita la salida de depuración para obtener información detallada:

`rpcmap.py -debug {{cadena_de_enlace}}`
