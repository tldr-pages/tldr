# ufw deny

> Blokkeer verkeer door de firewall.
> Meer informatie: <https://manned.org/ufw>.

- Weiger al het verkeer op een poort:

`sudo ufw deny {{poort}}`

- Weiger verkeer voor een protocol op een poort:

`sudo ufw deny {{poort}}/{{protocol}}`

- Weiger inkomend verkeer voor een protocol en voeg een opmerking ter documentatie toe:

`sudo ufw deny in {{protocol}} comment '{{opmerking}}'`

- Weiger al het verkeer vanaf een bronadres:

`sudo ufw deny from {{bronadres}}`

- Weiger al het inkomende verkeer vanaf het subnet 192.168.13.0/24:

`sudo ufw deny from 192.168.13.0/24`

- Weiger UDP-verkeer van 192.168.1.12 naar 192.168.1.100 op poort 8080:

`sudo ufw deny from 192.168.1.12 to 192.168.1.100 port 8080 proto udp`

- Weiger al het inkomende IGMP-verkeer naar 192.168.1.100 op de interface eth0:

`sudo ufw deny in on eth0 to 192.168.1.100 proto igmp`
