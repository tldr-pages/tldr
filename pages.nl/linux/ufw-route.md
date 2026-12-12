# ufw route

> Beheer regels voor verkeer dat via de host wordt gerouteerd of doorgestuurd.
> IP-forwarding moet in de kernel zijn ingeschakeld om gerouteerd verkeer door te laten.
> Meer informatie: <https://manned.org/ufw>.

- Sta het routeren van verkeer van de ene interface naar de andere toe:

`sudo ufw route allow in on {{eth0}} out on {{eth1}}`

- Sta het routeren van verkeer van een subnet naar een bestemming op een specifieke poort en een specifiek protocol toe:

`sudo ufw route allow from {{10.0.0.0/24}} to {{doeladres}} port {{poort}} proto {{protocol}}`

- Weiger het routeren van verkeer naar een doeladres:

`sudo ufw route deny to {{doeladres}}`

- Wijs gerouteerd verkeer af dat via een interface vertrekt:

`sudo ufw route reject out on {{interface}}`

- Voeg een routeregel voor een bronadres in op een specifieke positie:

`sudo ufw route insert {{nummer}} {{allow|deny|reject|limit}} from {{bronadres}}`

- Verwijder een routeregel:

`sudo ufw route delete {{regel}}`

- Verwijder een routeregel die doorgestuurd verkeer naar 192.168.0.12 weigert:

`sudo ufw route delete deny to 192.168.0.12`
