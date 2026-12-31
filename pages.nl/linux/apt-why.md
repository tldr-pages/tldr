# apt why

> Toon de reden waarom een pakket is geïnstalleerd.
> Opmerking: Vereist APT 3.1 of nieuwer. Accepteert slechts één pakket.
> Zie ook: `apt why-not`.
> Meer informatie: <https://manned.org/apt.8>.

- Toon de afhankelijkheidsketen die ervoor zorgt dat een pakket wordt geïnstalleerd:

`apt why {{pakket}}`

- Toon de reden zonder kleuruitvoer:

`apt why --no-color {{pakket}}`
