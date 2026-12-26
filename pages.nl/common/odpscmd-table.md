# odpscmd table

> Maak tabellen aan en wijzig ze in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Maak een tabel aan met partitie en levenscyclus:

`create table {{tabelnaam}} ({{kolom}} {{type}}) partitioned by ({{kolom}} {{type}}) lifecycle {{dagen}};`

- [Interactief] Maak een tabel aan op basis van de definitie van een andere tabel:

`create table {{tabelnaam}} like {{andere_tabel}};`

- [Interactief] Voeg een partitie toe aan een tabel:

`alter table {{tabelnaam}} add partition ({{partitiespecificatie}});`

- [Interactief] Verwijder een partitie uit een tabel:

`alter table {{tabelnaam}} drop partition ({{partitiespecificatie}});`

- [Interactief] Verwijder een tabel:

`drop table {{tabelnaam}};`
