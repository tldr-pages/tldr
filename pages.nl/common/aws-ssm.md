# aws ssm

> Werk veilig met AWS-resources en beheer ze.
> Opmerking: Voor interactieve sessies moet de Session Manager-plugin geïnstalleerd zijn.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ssm/>.

- Voer commando's uit op instanties:

`aws ssm send-command --instance-ids {{instance_id1 instance_id2 ...}} --document-name "AWS-RunShellScript" --parameters 'commands=["{{commando}}"]'`

- Controleer commando-aanroepen op een instantie:

`aws ssm list-command-invocations --instance-id "{{instance_id}}"`

- Controleer de uitvoer van een specifieke commando-aanroep:

`aws ssm list-command-invocations --command-id "{{commando_id}}" --details`

- Start een interactieve sessie met een instantie:

`aws ssm start-session --target "{{instance_id}}"`

- Start een port-forwarding-sessie naar een externe host:

`aws ssm start-session --target "{{instance_id}}" --document-name "AWS-StartPortForwardingSessionToRemoteHost" --parameters '{"portNumber":["{{externe_poort}}"],"localPortNumber":["{{lokale_poort}}"]}'`
