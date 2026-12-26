# aws ecr

> Push, pull en beheer containerimages.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ecr/>.

- Authenticeer Docker bij het standaardregister (gebruikersnaam is AWS):

`aws ecr get-login-password --region {{regio}} | {{docker login}} --username AWS --password-stdin {{aws_account_id}}.dkr.ecr.{{regio}}.amazonaws.com`

- Maak een repository aan:

`aws ecr create-repository --repository-name {{repository}} --image-scanning-configuration scanOnPush={{true|false}} --region {{regio}}`

- Tag een lokale image voor ECR:

`docker tag {{container_naam}}:{{tag}} {{aws_account_id}}.dkr.ecr.{{regio}}.amazonaws.com/{{container_naam}}:{{tag}}`

- Push een image naar een repository:

`docker push {{aws_account_id}}.dkr.ecr.{{regio}}.amazonaws.com/{{container_naam}}:{{tag}}`

- Pull een image uit een repository:

`docker pull {{aws_account_id}}.dkr.ecr.{{regio}}.amazonaws.com/{{container_naam}}:{{tag}}`

- Verwijder een image uit een repository:

`aws ecr batch-delete-image --repository-name {{repository}} --image-ids imageTag={{nieuwste}}`

- Verwijder een repository:

`aws ecr delete-repository --repository-name {{repository}} --force`

- Toon images binnen een repository:

`aws ecr list-images --repository-name {{repository}}`
