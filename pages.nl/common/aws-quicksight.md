# aws quicksight

> Maak, verwijder, toon, zoek en werk AWS QuickSight-entiteiten bij.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/quicksight/>.

- Toon datasets:

`aws quicksight list-data-sets --aws-account-id {{aws_account_id}}`

- Toon gebruikers:

`aws quicksight list-users --aws-account-id {{aws_account_id}} --namespace default`

- Toon groepen:

`aws quicksight list-groups --aws-account-id {{aws_account_id}} --namespace default`

- Toon dashboards:

`aws quicksight list-dashboards --aws-account-id {{aws_account_id}}`

- Toon gedetailleerde informatie over een dataset:

`aws quicksight describe-data-set --aws-account-id {{aws_account_id}} --data-set-id {{dataset_id}}`

- Toon wie toegang heeft tot de dataset en welke acties zij op de dataset kunnen uitvoeren:

`aws quicksight describe-data-set-permissions --aws-account-id {{aws_account_id}} --data-set-id {{dataset_id}}`
