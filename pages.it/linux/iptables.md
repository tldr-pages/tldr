# iptables

> Configura tabelle, catene e regole del firewall IPv4 del kernel Linux.
> Usa `ip6tables` per impostare regole per il traffico IPv6.
> Vedi anche: `iptables-save`, `iptables-restore`.
> Maggiori informazioni: <https://manned.org/iptables>.

- Visualizza catene, regole, contatori di pacchetti/byte e numeri di riga per la tabella filter:

`sudo iptables {{[-vnL --line-numbers|--verbose --numeric --list --line-numbers]}}`

- Imposta la regola di policy di una catena:

`sudo iptables {{[-P|--policy]}} {{catena}} {{regola}}`

- Aggiungi una regola alla policy di una catena per un IP:

`sudo iptables {{[-A|--append]}} {{catena}} {{[-s|--source]}} {{indirizzo_ip}} {{[-j|--jump]}} {{regola}}`

- Aggiungi una regola alla policy di una catena per un IP, considerando protocollo e porta:

`sudo iptables {{[-A|--append]}} {{catena}} {{[-s|--source]}} {{indirizzo_ip}} {{[-p|--protocol]}} {{tcp|udp|icmp|...}} --dport {{porta}} {{[-j|--jump]}} {{regola}}`

- Aggiungi una regola NAT per tradurre tutto il traffico dalla sottorete `192.168.0.0/24` all'IP pubblico dell'host:

`sudo iptables {{[-t|--table]}} {{nat}} {{[-A|--append]}} {{POSTROUTING}} {{[-s|--source]}} {{192.168.0.0/24}} {{[-j|--jump]}} {{MASQUERADE}}`

- Cancella una regola da una catena:

`sudo iptables {{[-D|--delete]}} {{catena}} {{numero_di_riga_della_regola}}`
