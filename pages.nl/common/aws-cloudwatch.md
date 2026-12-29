# aws cloudwatch

> Monitor AWS-resources voor inzicht in resourcegebruik, applicatieprestaties en operationele gezondheid binnen het hele systeem.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/>.

- Toon dashboards van je account:

`aws cloudwatch list-dashboards`

- Toon details van het opgegeven dashboard:

`aws cloudwatch get-dashboard --dashboard-name {{dashboard_naam}}`

- Toon metrieken:

`aws cloudwatch list-metrics`

- Toon alarmen:

`aws cloudwatch describe-alarms`

- Maak een alarm aan of werk het bij en koppel het aan een metriek:

`aws cloudwatch put-metric-alarm --alarm-name {{alarm_naam}} --evaluation-periods {{evaluatie_perioden}} --comparison-operator {{vergelijkingsoperator}}`

- Verwijder de opgegeven alarmen:

`aws cloudwatch delete-alarms --alarm-names {{alarm_namen}}`

- Verwijder de opgegeven dashboards:

`aws cloudwatch delete-dashboards --dashboard-names {{dashboard_namen}}`
