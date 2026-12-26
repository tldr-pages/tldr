# adb forward

> Stuur socketverbindingen door naar een aangesloten Android-apparaat of -emulator.
> Meer informatie: <https://developer.android.com/tools/adb>.

- Stuur een TCP-poort door naar de enige aangesloten emulator of het enige aangesloten apparaat:

`adb forward tcp:{{lokale_poort}} tcp:{{externe_poort}}`

- Stuur een TCP-poort door naar een specifieke emulator of specifiek apparaat (op apparaat-ID / [s]erienummer):

`adb -s {{apparaat_id}} forward tcp:{{lokale_poort}} tcp:{{externe_poort}}`

- Toon alle doorstuurregels:

`adb forward --list`

- Verwijder een doorstuurregel:

`adb forward --remove tcp:{{lokale_poort}}`

- Verwijder alle doorstuurregels:

`adb forward --remove-all`
