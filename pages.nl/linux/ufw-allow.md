# ufw allow

> Sta verkeer door de firewall toe.
> Meer informatie: <https://manned.org/ufw>.

- Sta al het verkeer op een poort toe:

`sudo ufw allow {{poort}}`

- Sta verkeer voor een protocol op een poort toe:

`sudo ufw allow {{poort}}/{{protocol}}`

- Sta inkomend verkeer voor een protocol toe en voeg een opmerking ter documentatie toe:

`sudo ufw allow in {{protocol}} comment '{{opmerking}}'`

- Sta al het verkeer vanaf een bronadres toe:

`sudo ufw allow from {{bronadres}}`

- Sta al het inkomende verkeer vanaf het subnet 192.168.13.0/24 toe:

`sudo ufw allow from 192.168.13.0/24`

- Sta TCP-verkeer van 192.168.1.12 naar 192.168.1.100 op poort 443 toe:

`sudo ufw allow from 192.168.1.12 to 192.168.1.100 port 443 proto tcp`

- Sta al het inkomende GRE-verkeer naar 192.168.1.100 op de interface eth0 toe:

`sudo ufw allow in on eth0 to 192.168.1.100 proto gre`
