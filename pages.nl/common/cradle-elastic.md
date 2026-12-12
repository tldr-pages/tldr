# cradle elastic

> Beheer de Elasticsearch-instanties van een Cradle-instantie.
> Meer informatie: <https://cradlephp.github.io/docs/3.B.-Reference-Command-Line-Tools.html#elastic>.

- Maak de Elasticsearch-index leeg:

`cradle elastic flush`

- Maak de Elasticsearch-index van een specifiek pakket leeg:

`cradle elastic flush {{pakket}}`

- Dien het Elasticsearch-schema in:

`cradle elastic map`

- Dien het Elasticsearch-schema van een specifiek pakket in:

`cradle elastic map {{pakket}}`

- Vul de Elasticsearch-indexen voor alle pakketten:

`cradle elastic populate`

- Vul de Elasticsearch-indexen voor een specifiek pakket:

`cradle elastic populate {{pakket}}`
