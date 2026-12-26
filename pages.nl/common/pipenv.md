# pipenv

> Eenvoudige en uniforme workflow voor Python-ontwikkeling.
> Beheer pakketten en de virtuele omgeving van een project.
> Meer informatie: <https://pypi.org/project/pipenv>.

- Maak een nieuw project aan:

`pipenv`

- Maak een nieuw project aan met Python 3:

`pipenv --three`

- Installeer een pakket:

`pipenv install {{pakket}}`

- Installeer alle afhankelijkheden van een project:

`pipenv install`

- Installeer alle afhankelijkheden van een project (inclusief dev-pakketten):

`pipenv install --dev`

- Verwijder een pakket:

`pipenv uninstall {{pakket}}`

- Start een shell binnen de aangemaakte virtuele omgeving:

`pipenv shell`

- Genereer een `requirements.txt` (lijst met afhankelijkheden) voor een project:

`pipenv lock --requirements`
