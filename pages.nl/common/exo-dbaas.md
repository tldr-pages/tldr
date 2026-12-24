# exo dbaas

> Beheer Exoscale DBaaS.
> Meer informatie: <https://community.exoscale.com/product/dbaas/>.

- Toon beschikbare typen databaseservices:

`exo dbaas type list`

- Toon beschikbare abonnementen voor een type databaseservice:

`exo dbaas type show {{database_service_type}} --plans`

- Maak een nieuwe databaseservice aan (er moet een IP-filter worden opgegeven om toegang tot de service te krijgen):

`exo dbaas create {{database_service_type}} {{database_service_type_plan}} {{database_service_naam}} --{{database_service_type}}-ip-filter {{1.2.3.4/32}}`

- Toon de verbindings-URI voor een databaseservice:

`exo dbaas show {{database_service_naam}} --uri`

- Stel een specifiek onderhoudstijdstip en een specifieke dag van de week in voor een databaseservice:

`exo dbaas update {{database_service_naam}} --maintenance-dow {{dag_van_de_week}} --maintenance-time {{UU:MM:SS}}`

- Toon de help voor een specifiek type databaseservice:

`exo dbaas {{subopdracht}} --help-{{database_service_type}}`
