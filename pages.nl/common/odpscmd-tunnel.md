# odpscmd tunnel

> Datatunnel in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Download een tabel naar een lokaal bestand:

`tunnel download {{tabelnaam}} {{pad/naar/bestand}};`

- [Interactief] Upload een lokaal bestand naar een tabelpartitie:

`tunnel upload {{pad/naar/bestand}} {{tabelnaam}}/{{partitiespecificatie}};`

- [Interactief] Upload een tabel met opgegeven veld- en recordscheidingstekens:

`tunnel upload {{pad/naar/bestand}} {{tabelnaam}} -fd {{veldscheidingsteken}} -rd {{recordscheidingsteken}};`

- [Interactief] Upload een tabel met meerdere threads:

`tunnel upload {{pad/naar/bestand}} {{tabelnaam}} -threads {{aantal}};`
