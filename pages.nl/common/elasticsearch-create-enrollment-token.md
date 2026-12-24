# elasticsearch-create-enrollment-token

> Maak enrollment-tokens aan voor Elasticsearch-nodes en Kibana-instanties.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/create-enrollment-token>.

- Maak een enrollment-token aan om een nieuwe Elasticsearch-node toe te voegen:

`elasticsearch-create-enrollment-token {{[-s|--scope]}} node`

- Maak een enrollment-token aan om een nieuwe Kibana-instantie toe te voegen:

`elasticsearch-create-enrollment-token {{[-s|--scope]}} kibana`

- Maak een enrollment-token aan en toon uitgebreide uitvoer:

`elasticsearch-create-enrollment-token {{[-s|--scope]}} node --verbose`

- Maak een enrollment-token aan voor een Kibana-instantie met een aangepaste Elasticsearch-URL:

`elasticsearch-create-enrollment-token {{[-s|--scope]}} kibana --url "{{ip_adres}}"`

- Toon help:

`elasticsearch-create-enrollment-token {{[-h|--help]}}`
