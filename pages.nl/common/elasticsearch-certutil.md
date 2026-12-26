# elasticsearch-certutil

> Genereer en beheer SSL-certificaten voor Elasticsearch-beveiliging.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/certutil>.

- Genereer een nieuwe Certificate Authority (CA) met standaardopties:

`elasticsearch-certutil ca`

- Genereer een nieuw certificaat met de ingebouwde CA:

`elasticsearch-certutil cert`

- Genereer certificaten niet-interactief en geef PEM-bestanden als uitvoer:

`elasticsearch-certutil cert {{[-s|--silent]}} --pem`

- Genereer HTTP-certificaten met de ingebouwde CA:

`elasticsearch-certutil http`

- Genereer transportcertificaten niet-interactief:

`elasticsearch-certutil transport {{[-s|--silent]}}`

- Genereer een certificate signing request (CSR):

`elasticsearch-certutil csr`

- Genereer versleutelde keystore-wachtwoorden:

`elasticsearch-certutil password`

- Genereer een keystore-wachtwoord met een opgegeven waarde:

`elasticsearch-certutil password --pass {{wachtwoord}}`
