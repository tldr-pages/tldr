# eject

> Éjecte les CD, disquettes et les bandes magnétiques.
> Plus d'informations : <https://manned.org/eject>.

- Affiche l'appareil par défaut :

`eject {{[-d|--default]}}`

- Éjecte l'appareil par défaut :

`eject`

- Éjecte un appareil spécifique (l'ordre par défaut est CD-ROM, SCSI, Disquette puis bande magnétique) :

`eject {{/dev/cdrom}}`

- Bascule le support d'appareil en mode ouvert ou fermé :

`eject {{[-T|--traytoggle]}} {{/dev/cdrom}}`

- Éjecte un CD :

`eject {{[-r|--cdrom]}} {{/dev/cdrom}}`

- Éjecte une disquette :

`eject {{[-f|--floppy]}} {{/mnt/disquette}}`

- Éjecte une bande magnétique :

`eject {{[-q|--tape]}} {{/mnt/bande}}`
