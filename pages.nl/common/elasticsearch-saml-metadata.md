# elasticsearch-saml-metadata

> Genereer SAML Service Provider-metadata voor het configureren van een SAML Identity Provider.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/saml-metadata>.

- Genereer SAML-metadata voor een specifieke realm en print deze naar `stdout`:

`elasticsearch-saml-metadata --realm {{realm_naam}}`

- Genereer SAML-metadata en schrijf deze naar een specifiek bestand:

`elasticsearch-saml-metadata --realm {{realm_naam}} --out {{pad/naar/bestand.xml}}`

- Toon help:

`elasticsearch-saml-metadata {{[-h|--help]}}`
