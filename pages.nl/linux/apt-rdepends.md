# apt rdepends

> Toon de reverse dependencies van een pakket, d.w.z. de pakketten die ervan afhankelijk zijn.
> Zie ook: `apt depends`.
> Meer informatie: <https://manned.org/apt.8>.

- Toon de pakketten die van een pakket afhankelijk zijn:

`apt rdepends {{pakket}}`

- Toon de reverse dependencies van meerdere pakketten:

`apt rdepends {{pakket1 pakket2 ...}}`

- Toon alleen de reverse dependencies die momenteel geïnstalleerd zijn:

`apt rdepends --installed {{pakket}}`

- Toon de reverse dependencies recursief:

`apt rdepends --recurse {{pakket}}`
