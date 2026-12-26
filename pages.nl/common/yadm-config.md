# yadm config

> Geef opties door aan het configuratiebestand van yadm. Wijzig de `.config` van de repository die door yadm wordt beheerd.
> Meer informatie: <https://github.com/TheLocehiliosan/yadm/blob/master/yadm.md#configuration>.

- Stel de Git-configuratie van yadm in of werk deze bij:

`yadm config {{sleutel.binnenste-sleutel}} {{waarde}}`

- Haal een waarde op uit de Git-configuratie van yadm:

`yadm config --get {{sleutel}}`

- Verwijder een waarde uit de Git-configuratie van yadm:

`yadm config --unset {{sleutel}}`

- Toon alle waarden in de Git-configuratie van yadm:

`yadm config --list`
