# git unpack-objects

> Git-commando om objecten uit een verpakt archief uit te pakken.
> Meer informatie: <https://git-scm.com/docs/git-unpack-objects>.

- Simuleer het packbestand zonder objecten uit te pakken:

`git <{{pack-bestand.pack}} unpack-objects -n`

- Onderdruk de voortgang in procenten die het commando normaal toont:

`git <{{pack-bestand.pack}} unpack-objects -q`

- Pak een corrupt packbestand uit voorbij de eerste corruptie:

`git <{{pack-bestand.pack}} unpack-objects -r`

- Schrijf geen objecten met beschadigde inhoud of links:

`git <{{pack-bestand.pack}} unpack-objects --strict`

- Stop met een fout bij een pack dat groter is dan `size`:

`git <{{pack-bestand.pack}} unpack-objects --max-input-size={{grootte}}`
