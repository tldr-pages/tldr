# tlmgr search

> Zoek naar TeX Live-pakketten met een (Perl-)`regex`.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#search>.

- Zoek op pakketnaam en beschrijving in alle lokaal geïnstalleerde pakketten met een specifieke `regex`:

`tlmgr search "{{regex}}"`

- Zoek op alle bestandsnamen van alle lokaal geïnstalleerde pakketten met een `regex`:

`tlmgr search --file "{{regex}}"`

- Zoek op alle bestandsnamen, pakketnamen en beschrijvingen van alle lokaal geïnstalleerde pakketten met een `regex`:

`tlmgr search --all "{{regex}}"`

- Doorzoek de TeX Live-database in plaats van de lokale installatie:

`tlmgr search --global "{{regex}}"`

- Beperk de overeenkomsten voor pakketnamen en beschrijvingen (maar niet voor bestandsnamen) tot hele woorden:

`tlmgr search --all --word "{{regex}}"`
