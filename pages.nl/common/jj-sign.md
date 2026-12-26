# jj sign

> Onderteken revisies cryptografisch.
> Vereist het instellen van een backend voor het ondertekenen van commits.
> Zie ook: `jj unsign`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-sign>.

- Onderteken revisies die zijn ingesteld via de instelling `revsets.sign`:

`jj sign`

- Onderteken een specifieke revisie:

`jj sign {{[-r|--revision]}} {{revset}}`

- Onderteken meerdere revisies:

`jj sign {{[-r|--revision]}} {{revset1}} {{[-r|--revision]}} {{revset2}}`

- Onderteken revisies met een specifieke ondertekeningssleutel:

`jj sign --key {{sleutel_id}} {{[-r|--revision]}} {{revset}}`
