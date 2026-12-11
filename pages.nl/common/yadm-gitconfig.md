# yadm gitconfig

> Geef opties door aan `git config`. Wijzig de `.gitconfig` van de repository die door yadm wordt beheerd.
> Zie ook: `git config`.
> Meer informatie: <https://github.com/TheLocehiliosan/yadm/blob/master/yadm.md#commands>.

- Werk een Git-configuratiewaarde bij of stel deze in:

`yadm gitconfig {{sleutel.binnenste-sleutel}} {{waarde}}`

- Haal een waarde op uit de Git-configuratie van yadm:

`yadm gitconfig --get {{sleutel}}`

- Verwijder een waarde uit de Git-configuratie van yadm:

`yadm gitconfig --unset {{sleutel}}`

- Toon alle waarden in de Git-configuratie van yadm:

`yadm gitconfig --list`
