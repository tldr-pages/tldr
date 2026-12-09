# dnf reposync

> Synchroniseer pakketten en metadata van een externe DNF-repository naar een lokale map.
> Niet standaard onderdeel van `dnf`, maar ondersteund via `dnf-plugins-core`.
> Meer informatie: <https://dnf-plugins-core.readthedocs.io/en/latest/reposync.html>.

- Synchroniseer alle pakketten uit de repository met id `repo_naam` naar een submap `repo_naam` van de huidige werkmap:

`dnf reposync --repoid {{repo_naam}}`

- Synchroniseer alle pakketten en geef een eigen opslaglocatie op:

`dnf reposync --repoid {{repo_naam}} {{[-p|--download-path]}} {{pad/naar/map}}`

- Synchroniseer alle pakketten en metadata:

`dnf reposync --repoid {{repo_naam}} --download-metadata`

- Download alleen de nieuwste pakketten per repository:

`dnf reposync --repoid {{repo_naam}} {{[-n|--newest-only]}}`

- Toon alleen de URL's van wat zou worden gedownload, zonder te downloaden:

`dnf reposync --repoid {{repo_naam}} {{[-u|--urls]}}`

- Probeer de tijdstempels van de gedownloade bestanden gelijk te zetten aan die aan de externe kant:

`dnf reposync --repoid {{repo_naam}} --remote-time`
