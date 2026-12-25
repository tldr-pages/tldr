# systemd-id128

> Genereer en toon sd-128-identificaties.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-id128.html>.

- Genereer een nieuwe willekeurige identificatie:

`systemd-id128 new`

- Toon de identificatie van de huidige machine:

`systemd-id128 machine-id`

- Toon de identificatie van de huidige opstart:

`systemd-id128 boot-id`

- Toon de identificatie van de huidige service-aanroep (beschikbaar in systemd-services):

`systemd-id128 invocation-id`

- Genereer een nieuwe willekeurige identificatie en toon deze als UUID (vijf groepen cijfers gescheiden door koppeltekens):

`systemd-id128 new {{[-u|--uuid]}}`
