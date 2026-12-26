# arp-scan

> Envía paquetes ARP a los hosts (especificados como direcciones IP o nombres de host) para escanear la red local.
> Vea también: `ip neighbor`.
> Más información: <https://github.com/royhills/arp-scan>.

- Escanea la red local actual:

`arp-scan {{[-l|--localnet]}}`

- Escanea un host específico:

`arp-scan {{10.0.0.1}}`

- Escanea una red IP con una máscara de bits personalizada:

`arp-scan {{192.168.1.1}}/{{24}}`

- Escanea una red IP dentro de un rango personalizado:

`arp-scan {{127.0.0.0}}-{{127.0.0.31}}`

- Escanea una red IP con una máscara de red personalizada:

`arp-scan {{10.0.0.0}}:{{255.255.255.0}}`

- Especifica una interfaz que se utilizará para el escaneo:

`arp-scan {{10.0.0.1}} {{[-I|--interface]}} {{nombre_de_la_interfaz}}`
