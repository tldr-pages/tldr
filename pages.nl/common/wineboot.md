# wineboot

> Simuleer een Windows-herstart, of initialiseer, werk bij of sluit een Wine-prefix af.
> Meer informatie: <https://manned.org/wineboot>.

- Voer een gesimuleerde herstart van de Wine-prefix uit:

`wineboot`

- Initialiseer of werk de prefix bij (bijv. na een upgrade van Wine):

`wineboot {{[-u|--update]}}`

- Herstart Wine zonder een volledige boot uit te voeren:

`wineboot {{[-r|--restart]}}`

- Sluit de Wine-sessie af zonder te herstarten:

`wineboot {{[-s|--shutdown]}}`

- Beëindig de huidige sessie en forceer het sluiten van niet-reagerende processen:

`wineboot {{[-ef|--end-session --force]}}`

- Beëindig alle processen in de prefix zonder opruiming:

`wineboot {{[-k|--kill]}}`

- Toon de help:

`wineboot {{[-h|--help]}}`
