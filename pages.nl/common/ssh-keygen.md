# ssh-keygen

> Genereer SSH-sleutels die gebruikt worden voor authenticatie, wachtwoordloos inloggen en meer.
> Zie ook: `ssh-copy-id`.
> Meer informatie: <https://man.openbsd.org/ssh-keygen>.

- Genereer een sleutel interactief:

`ssh-keygen`

- Genereer een ed25519-sleutel met 32 key derivation function-rondes en sla de sleutel op in een specifiek bestand:

`ssh-keygen -f {{~/.ssh/bestandsnaam}} -t ed25519 -a 32`

- Genereer een RSA-sleutel van 4096 bit met een e-mailadres als commentaar:

`ssh-keygen -t rsa -b 4096 -C "{{commentaar|e-mailadres}}"`

- Verwijder de sleutels van een host uit het `known_hosts`-bestand (handig wanneer een bekende host een nieuwe sleutel heeft):

`ssh-keygen -R {{externe_host}}`

- Haal de vingerafdruk van een sleutel op in MD5 hex:

`ssh-keygen -f {{~/.ssh/bestandsnaam}} -l -E md5`

- Wijzig het wachtwoord van een sleutel:

`ssh-keygen -f {{~/.ssh/bestandsnaam}} -p`

- Wijzig het type van het sleutelformaat (bijvoorbeeld van OPENSSH-formaat naar PEM), het bestand wordt ter plekke herschreven:

`ssh-keygen -f {{~/.ssh/OpenSSH_privésleutel}} -p -m PEM`

- Haal de publieke sleutel op uit de privésleutel:

`ssh-keygen -f {{~/.ssh/OpenSSH_privésleutel}} -y`
