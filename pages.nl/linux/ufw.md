# ufw

> Uncomplicated Firewall.
> Frontend voor `iptables` die het configureren van een firewall eenvoudiger moet maken.
> Sommige subcommando's zoals `allow`, `enable`, `delete`, enz. hebben hun eigen documentatie.
> Meer informatie: <https://manned.org/ufw>.

- Schakel `ufw` in/uit:

`sudo ufw {{enable|disable}}`

- Toon `ufw`-regels, samen met hun nummers:

`sudo ufw status numbered`

- Sta inkomend verkeer op poort 5432 op deze host toe met een opmerking die de dienst aanduidt:

`sudo ufw allow 5432 comment "{{Dienst}}"`

- Sta alleen TCP-verkeer van 192.168.0.4 naar elk adres op deze host, op poort 22, toe:

`sudo ufw allow proto tcp from 192.168.0.4 to any port 22`

- Sta verkeer van elk IP-adres in het subnet 192.168.0/24 naar deze host, via poort 53, alleen op de interface eth0 toe:

`sudo ufw allow in on eth0 from 192.168.0.0/24 to any port 53`

- Weiger verkeer op poort 80 op deze host:

`sudo ufw deny 80`

- Weiger al het UDP-verkeer naar poorten in het bereik 8412:8500:

`sudo ufw deny proto udp from any to any port 8412:8500`

- Verwijder een bepaalde regel. Het regelnummer kan worden opgehaald met het commando `ufw status numbered`:

`sudo ufw delete {{regelnummer}}`
