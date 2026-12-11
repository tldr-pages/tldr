# dolt checkout

> Zet de werkboom of tabellen terug naar een branch of commit.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-checkout>.

- Schakel over naar een branch:

`dolt checkout {{branchnaam}}`

- Draai niet-gestagede wijzigingen aan een tabel terug:

`dolt checkout {{tabel}}`

- Maak een nieuwe branch aan en schakel erover:

`dolt checkout -b {{branchnaam}}`

- Maak een nieuwe branch aan op basis van een opgegeven commit en schakel erover:

`dolt checkout -b {{branchnaam}} {{commit}}`
