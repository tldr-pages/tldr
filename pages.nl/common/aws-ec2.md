# aws ec2

> Beheer AWS EC2-instanties en -volumes.
> Biedt veilige en schaalbare rekencapaciteit in de AWS-cloud voor snellere ontwikkeling en uitrol van applicaties.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ec2/>.

- Toon informatie over een specifieke instantie:

`aws ec2 describe-instances --instance-ids {{instance_id}}`

- Toon informatie over alle instanties:

`aws ec2 describe-instances`

- Toon informatie over alle EC2-volumes:

`aws ec2 describe-volumes`

- Verwijder een EC2-volume:

`aws ec2 delete-volume --volume-id {{volume_id}}`

- Maak een snapshot van een EC2-volume:

`aws ec2 create-snapshot --volume-id {{volume_id}}`

- Toon beschikbare AMI's (Amazon Machine Images):

`aws ec2 describe-images`

- Toon een lijst van alle beschikbare EC2-commando's:

`aws ec2 help`

- Toon de help voor een specifiek EC2-subcommando:

`aws ec2 {{subcommand}} help`
