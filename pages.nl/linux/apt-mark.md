# apt-mark

> Hulpprogramma om de status van geïnstalleerde pakketten te wijzigen.
> Meer informatie: <https://manned.org/apt-mark>.

- Markeer een pakket als automatisch geïnstalleerd:

`sudo apt-mark auto {{pakket}}`

- Houd een pakket op de huidige versie en voorkom updates ervan:

`sudo apt-mark hold {{pakket}}`

- Sta toe dat een pakket weer wordt bijgewerkt:

`sudo apt-mark unhold {{pakket}}`

- Toon handmatig geïnstalleerde pakketten:

`apt-mark showmanual`

- Toon vastgehouden pakketten die niet worden bijgewerkt:

`apt-mark showhold`
