# aws ce

> Voer kostenbeheeracties uit via de AWS Cost Explorer-service.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ce/>.

- Maak een anomaliemonitor aan:

`aws ce create-anomaly-monitor --monitor {{monitor_naam}} --monitor-type {{monitor_type}}`

- Maak een anomalie-abonnement aan:

`aws ce create-anomaly-subscription --subscription {{abonnement_naam}} --monitor-arn {{monitor_arn}} --subscribers {{abonnees}}`

- Toon anomalieën:

`aws ce get-anomalies --monitor-arn {{monitor_arn}} --start-time {{start_tijd}} --end-time {{eind_tijd}}`

- Toon kosten en gebruik:

`aws ce get-cost-and-usage --time-period {{start_datum}}/{{eind_datum}} --granularity {{granularity}} --metrics {{metrieken}}`

- Toon de kostenprognose:

`aws ce get-cost-forecast --time-period {{start_datum}}/{{eind_datum}} --granularity {{granularity}} --metric {{metriek}}`

- Toon het gebruik van reserveringen:

`aws ce get-reservation-utilization --time-period {{start_datum}}/{{eind_datum}} --granularity {{granularity}}`

- Toon definities van kostencategorieën:

`aws ce list-cost-category-definitions`

- Tag een resource:

`aws ce tag-resource --resource-arn {{resource_arn}} --tags {{tags}}`
