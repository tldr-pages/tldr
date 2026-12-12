# ssh-keyscan

> Haal de publieke SSH-sleutels van externe hosts op.
> Meer informatie: <https://man.openbsd.org/ssh-keyscan>.

- Haal alle publieke SSH-sleutels van een externe host op:

`ssh-keyscan {{hostnaam}}`

- Haal alle publieke SSH-sleutels op van een externe host die op een specifieke poort luistert:

`ssh-keyscan -p {{poort}} {{hostnaam}}`

- Haal bepaalde typen publieke SSH-sleutels van een externe host op:

`ssh-keyscan -t {{rsa,dsa,ecdsa,ed25519}} {{hostnaam}}`

- Werk het SSH-bestand `known_hosts` handmatig bij met de vingerafdruk van een opgegeven host:

`ssh-keyscan -H {{hostnaam}} >>~/.ssh/known_hosts`
