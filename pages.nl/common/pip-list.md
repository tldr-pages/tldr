# pip list

> Toon geïnstalleerde Python-pakketten.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_list/>.

- Toon geïnstalleerde pakketten:

`pip list`

- Toon verouderde pakketten die kunnen worden geüpgraded:

`pip list {{[-o|--outdated]}}`

- Toon pakketten die up-to-date zijn:

`pip list {{[-u|--uptodate]}}`

- Toon pakketten in JSON-formaat:

`pip list --format json`

- Toon pakketten die niet door andere pakketten vereist zijn:

`pip list --not-required`

- Toon alleen pakketten die in de user-site zijn geïnstalleerd:

`pip list --user`

- Toon pakketten en sluit bewerkbare pakketten uit de uitvoer uit:

`pip list --exclude-editable`

- Toon pakketten in freeze-formaat (anders dan `pip freeze` toont dit geen informatie over bewerkbare installaties):

`pip list --format freeze`
