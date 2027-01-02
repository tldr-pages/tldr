# git effort

> Toon hoeveel activiteit een bestand heeft gehad, met commits per bestand en "actieve dagen", d.w.z. het totale aantal dagen met bijdragen aan het bestand.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-effort>.

- Toon elk bestand in de repository met commits en actieve dagen:

`git effort`

- Toon bestanden die door een bepaald aantal commits of meer zijn gewijzigd, met commits en actieve dagen:

`git effort --above {{5}}`

- Toon bestanden die door een specifieke auteur zijn gewijzigd, met commits en actieve dagen:

`git effort -- --author="{{gebruikersnaam}}"`

- Toon bestanden die sinds een specifiek tijdstip/datum zijn gewijzigd, met commits en actieve dagen:

`git effort -- --since="{{last month}}"`

- Toon alleen de opgegeven bestanden of mappen, met commits en actieve dagen:

`git effort {{pad/naar/bestand_of_map1 pad/naar/bestand_of_map2 ...}}`

- Toon alle bestanden in een specifieke map, met commits en actieve dagen:

`git effort {{pad/naar/map/*}}`
