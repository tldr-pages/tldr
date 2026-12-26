# odpscmd

> Opdrachtregelprogramma voor Aliyun ODPS (Open Data Processing Service).
> Sommige subcommando's zoals `inst` hebben hun eigen documentatie.
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- Start de opdrachtregel met een aangepast configuratiebestand:

`odpscmd --config={{odps_config.ini}}`

- [Interactief] Schakel over naar een ander project:

`use {{projectnaam}};`

- [Interactief] Toon tabellen in het huidige project:

`show tables;`

- [Interactief] Beschrijf een tabel:

`desc {{tabelnaam}};`

- [Interactief] Toon de partities van een tabel:

`show partitions {{tabelnaam}};`

- [Interactief] Beschrijf een partitie:

`desc {{tabelnaam}} partition ({{partitiespecificatie}});`
