# tlmgr gui

> Start een grafische gebruikersinterface voor `tlmgr`.
> `tlmgr gui` is afhankelijk van het pakket `perl-tk`, dat handmatig moet worden geïnstalleerd.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#gui>.

- Start een GUI voor `tlmgr`:

`sudo tlmgr gui`

- Start een GUI met opgave van de achtergrondkleur:

`sudo tlmgr gui -background "{{#f39bc3}}"`

- Start een GUI met opgave van de voorgrondkleur:

`sudo tlmgr gui -foreground "{{#0ef3bd}}"`

- Start een GUI met opgave van het lettertype en de lettergrootte:

`sudo tlmgr gui -font "{{helvetica 18}}"`

- Start een GUI met een specifieke geometrie:

`sudo tlmgr gui -geometry {{breedte}}x{{hoogte}}-{{xpos}}+{{ypos}}`

- Start een GUI en geef een willekeurige X-resourcestring mee:

`sudo tlmgr gui -xrm {{x_resource}}`
