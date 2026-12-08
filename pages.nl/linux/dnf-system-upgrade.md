# dnf system-upgrade

> Upgrade Fedora naar een nieuwe hoofdversie.
> Meer informatie: <https://dnf5.readthedocs.io/en/latest/commands/system-upgrade.8.html>.

- Bereid het systeem voor door alle geïnstalleerde pakketten te upgraden:

`sudo dnf upgrade --refresh`

- Download de pakketten die nodig zijn voor de nieuwe release:

`sudo dnf system-upgrade download --releasever {{release_versie}}`

- Herstart en start het upgradeproces:

`sudo dnf system-upgrade reboot`

- Toon de status van de huidige upgradetransactie:

`sudo dnf system-upgrade status`

- Toon logs van eerdere upgradepogingen:

`sudo dnf system-upgrade log`

- Verwijder gecachte upgradegegevens en -pakketten:

`sudo dnf system-upgrade clean`
