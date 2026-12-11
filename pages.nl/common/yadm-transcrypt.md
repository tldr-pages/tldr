# yadm transcrypt

> Als `transcrypt` is geïnstalleerd, kun je opties er rechtstreeks aan doorgeven.
> Met de omgeving geconfigureerd voor gebruik van de yadm-repository.
> Transcrypt maakt transparante versleuteling en ontsleuteling van bestanden in een Git-repository mogelijk.
> Meer informatie: <https://github.com/elasticdog/transcrypt#command-line-options>.

- Stel de symmetrische versleutelingsmethode in die voor versleuteling wordt gebruikt:

`yadm transcrypt {{[-c|--cipher]}} {{versleutelingsmethode}}`

- Geef het wachtwoord op waaruit de sleutel wordt afgeleid:

`yadm transcrypt {{[-p|--password]}} {{wachtwoord}}`

- Ga uit van ja en accepteer de standaardwaarden voor niet-opgegeven opties:

`yadm transcrypt {{[-y|--yes]}}`

- Toon de versleutelingsmethode en het wachtwoord van de huidige repository:

`yadm transcrypt {{[-d|--display]}}`

- Versleutel alle versleutelde bestanden opnieuw met nieuwe inloggegevens:

`yadm transcrypt {{[-r|--rekey]}}`
