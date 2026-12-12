# elasticsearch-keystore

> Beheer beveiligde instellingen (bijv. wachtwoorden, tokens en inloggegevens) die door Elasticsearch worden gebruikt.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/elasticsearch-keystore>.

- Maak een nieuwe keystore aan (niet met een wachtwoord beveiligd):

`elasticsearch-keystore create`

- Maak een nieuwe met een wachtwoord beveiligde keystore aan:

`elasticsearch-keystore create -p`

- Voeg interactief een instelling toe:

`elasticsearch-keystore add {{instelling_naam}}`

- Voeg een instelling toe vanuit `stdin`:

`echo "{{instelling_waarde}}" | elasticsearch-keystore add --stdin {{instelling_naam}}`

- Verwijder een instelling uit de keystore:

`elasticsearch-keystore remove {{instelling_naam}}`

- Wijzig het wachtwoord van de keystore:

`elasticsearch-keystore passwd`

- Toon alle instellingen die in de keystore zijn opgeslagen:

`elasticsearch-keystore list`

- Upgrade het keystore-formaat (na een Elasticsearch-upgrade):

`elasticsearch-keystore upgrade`
