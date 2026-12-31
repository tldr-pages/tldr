# apt-key

> Sleutelbeheerprogramma voor de APT-pakketbeheerder op Debian en Ubuntu.
> Opmerking: Dit commando is verouderd (behalve het gebruik van `apt-key del` in maintainer-scripts).
> Meer informatie: <https://manned.org/apt-key>.

- Toon vertrouwde sleutels:

`apt-key list`

- Voeg een sleutel toe aan de vertrouwde sleutelopslag:

`apt-key add {{publieke_sleutel.asc}}`

- Verwijder een sleutel uit de vertrouwde sleutelopslag:

`apt-key del {{sleutel_id}}`

- Voeg een externe sleutel toe aan de vertrouwde sleutelopslag:

`wget {{[-qO|--quiet --output-document]}} - {{https://host.tld/filename.key}} | apt-key add -`

- Voeg een sleutel van een keyserver toe met alleen de sleutel-ID:

`apt-key adv --keyserver {{pgp.mit.edu}} --recv {{sleutel_id}}`
