# git flow

> Een verzameling Git-extensies voor bewerkingen op repositoryniveau.
> Meer informatie: <https://github.com/nvie/gitflow>.

- Initialiseer het in een bestaande Git-repository:

`git flow init`

- Begin met ontwikkelen op een featurebranch op basis van `develop`:

`git flow feature start {{feature}}`

- Rond de ontwikkeling op een featurebranch af, voeg deze samen met de `develop`-branch en verwijder de featurebranch:

`git flow feature finish {{feature}}`

- Publiceer een feature op de externe server:

`git flow feature publish {{feature}}`

- Haal een feature op die door een andere gebruiker is gepubliceerd:

`git flow feature pull origin {{feature}}`
