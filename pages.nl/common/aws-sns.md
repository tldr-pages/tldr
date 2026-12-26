# aws sns

> Maak topics en abonnementen aan, verstuur en ontvang berichten en monitor gebeurtenissen en logs voor de Amazon Simple Notification Service.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/sns/>.

- Toon alle objecten van een specifiek type:

`aws sns list-{{origination-numbers|phone-numbers-opted-out|platform-applications|sms-sandbox-phone-numbers|subscriptions|topics}}`

- Maak een topic met een specifieke naam aan en toon de Amazon Resource Name (ARN):

`aws sns create-topic --name {{naam}}`

- Abonneer een e-mailadres op het topic met een specifieke ARN en toon de ARN van het abonnement:

`aws sns subscribe --topic-arn {{topic_ARN}} --protocol email --notification-endpoint {{e-mail}}`

- Publiceer een bericht naar een specifiek topic of telefoonnummer en toon de bericht-ID:

`aws sns publish {{--topic-arn "arn:aws:sns:us-west-2:123456789012:topic-name"|--phone-number +1-555-555-0100}} --message file://{{pad/naar/bestand}}`

- Verwijder het abonnement met een specifieke ARN van het bijbehorende topic:

`aws sns unsubscribe --subscription-arn {{abonnement_ARN}}`

- Maak een platform-endpoint aan:

`aws sns create-platform-endpoint --platform-application-arn {{platform_application_ARN}} --token {{token}}`

- Voeg een statement toe aan het toegangsbeleid van een topic:

`aws sns add-permission --topic-arn {{topic_ARN}} --label {{topic_label}} --aws-account-id {{account_id}} --action-name {{AddPermission|CreatePlatformApplication|DeleteEndpoint|GetDataProtectionPolicy|GetEndpointAttributes|Subscribe|...}}`

- Voeg een tag toe aan het topic met een specifieke ARN:

`aws sns tag-resource --resource-arn {{topic_ARN}} --tags {{Key=tag1_key Key=tag2_key,Value=tag2_value ...}}`
