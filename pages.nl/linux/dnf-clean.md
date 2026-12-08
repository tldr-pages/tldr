# dnf clean

> Ruim tijdelijke bestanden op die worden bewaard voor repositories van Red Hat-gebaseerde systemen.
> Meer informatie: <https://dnf.readthedocs.io/en/latest/command_ref.html#clean-command>.

- Verwijder cachebestanden die zijn gegenereerd uit de repository-metadata:

`dnf clean dbcache`

- Markeer de repository-metadata als verlopen:

`dnf clean expire-cache`

- Verwijder repository-metadata:

`dnf clean metadata`

- Verwijder alle gecachte pakketten van het systeem:

`dnf clean packages`

- Ruim alle DNF-repositoryspecifieke metadata en gecachte bestanden op (alles hierboven):

`dnf clean all`
