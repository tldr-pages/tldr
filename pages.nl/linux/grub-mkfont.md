# grub-mkfont

> Converteer veelgebruikte lettertypebestandsformaten naar het PF2-formaat dat GRUB gebruikt.
> Meer informatie: <https://manned.org/grub-mkfont>.

- Converteer een lettertype naar PF2:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} {{pad/naar/lettertype.ttf}}`

- Converteer een lettertype op een specifieke grootte:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} {{[-s|--size]}} {{24}} {{pad/naar/lettertype.ttf}}`

- Converteer alleen tekens in specifieke Unicode-bereiken:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} {{[-r|--range]}} {{0x20-0x7E,0xA0-0xFF}} {{pad/naar/lettertype.ttf}}`

- Stel de naam van de lettertypefamilie van de uitvoer in:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} {{[-n|--name]}} "{{naam_lettertypefamilie}}" {{pad/naar/lettertype.ttf}}`

- Converteer een lettertype naar vet en forceer automatische hinting:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} {{[-b|--bold]}} {{[-a|--force-autohint]}} {{pad/naar/lettertype.ttf}}`

- Schakel hinting uit en negeer ingebedde bitmaps:

`grub-mkfont {{[-o|--output]}} {{pad/naar/uitvoer.pf2}} --no-hinting --no-bitmap {{pad/naar/lettertype.ttf}}`
