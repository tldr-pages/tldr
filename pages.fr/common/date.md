# date

> Définir ou afficher la date du système.
> Plus d'informations : <https://www.gnu.org/software/coreutils/manual/html_node/date-invocation.html>.

- Affiche la date actuelle au format de la locale par défaut :

`date +%c`

- Affiche la date actuelle en UTC, au format ISO 8601 :

`date {{[-u|--utc]}} +%Y-%m-%dT%H:%M:%SZ`

- Affiche la date actuelle sous forme d'horodatage Unix (secondes écoulées depuis l'epoch Unix) :

`date +%s`

- Convertit une date donnée sous forme d'horodatage Unix au format par défaut :

`date {{[-d|--date]}} @{{1473305798}}`

- Convertit une date donnée au format d'horodatage Unix :

`date {{[-d|--date]}} "{{2018-09-01 00:00}}" +%s {{[-u|--utc]}}`

- Affiche la date actuelle au format RFC-3339 (`YYYY-MM-DD hh:mm:ss+TZ`) en précisant sa précision :

`date --rfc-3339 {{date|seconds|ns}}`

- Définit la date actuelle au format `MMDDhhmmYYYY.ss` (`YYYY` et `.ss` sont facultatifs) :

`sudo date {{093023592021.59}}`

- Affiche le numéro de la semaine ISO actuelle :

`date +%V`
