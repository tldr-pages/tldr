# git fsck

> Controleer de geldigheid en connectiviteit van nodes in de index van een Git-repository.
> Opmerking: Brengt geen wijzigingen aan.
> Zie ook: `git gc`.
> Meer informatie: <https://git-scm.com/docs/git-fsck>.

- Controleer de huidige repository:

`git fsck`

- Toon alle gevonden tags:

`git fsck --tags`

- Toon alle gevonden rootnodes:

`git fsck --root`

- Toon alle onbereikbare en dangling objecten, negeer reflogs en voer een volledige integriteitscontrole uit:

`git fsck --dangling --no-reflogs --unreachable --full`

- Controleer alleen de connectiviteit (sla de controle van de objectintegriteit over):

`git fsck --connectivity-only`
