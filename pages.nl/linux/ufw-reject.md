# ufw reject

> Wijs verkeer door de firewall af.
> Vergelijkbaar met `ufw deny`, maar stuurt een afwijzingsbericht in plaats van pakketten stilzwijgend te laten vallen.
> Meer informatie: <https://manned.org/ufw>.

- Wijs al het verkeer op een poort af:

`sudo ufw reject {{poort}}`

- Wijs verkeer voor een protocol op een poort af:

`sudo ufw reject {{poort}}/{{protocol}}`

- Wijs inkomend verkeer voor een protocol af en voeg een opmerking ter documentatie toe:

`sudo ufw reject in {{protocol}} comment '{{opmerking}}'`

- Wijs al het verkeer vanaf een bronadres af:

`sudo ufw reject from {{bronadres}}`

- Wijs al het inkomende verkeer vanaf het subnet 192.168.13.0/24 af:

`sudo ufw reject from 192.168.13.0/24`

- Wijs verkeer van een bronadres naar een bestemming op een specifieke poort en een specifiek protocol af:

`sudo ufw reject from {{bronadres}} to {{doeladres}} port {{poort}} proto {{protocol}}`

- Wijs al het inkomende verkeer op een interface naar een doel-IP af:

`sudo ufw reject in on {{interface}} to {{doeladres}}`
