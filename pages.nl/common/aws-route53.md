# aws route53

> CLI voor AWS Route53 - Route 53 is een zeer beschikbare en schaalbare webservice voor het Domain Name System (DNS).
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/route53/>.

- Toon alle gehoste zones, zowel privé als publiek:

`aws route53 list-hosted-zones`

- Toon alle records in een zone:

`aws route53 list-resource-record-sets --hosted-zone-id {{zone_id}}`

- Maak een nieuwe, publieke zone aan met een verzoekidentifier om de bewerking veilig opnieuw te proberen:

`aws route53 create-hosted-zone --name {{naam}} --caller-reference {{verzoek_identifier}}`

- Verwijder een zone (als de zone niet-standaard SOA- en NS-records heeft, mislukt het commando):

`aws route53 delete-hosted-zone --id {{zone_id}}`

- Test DNS-resolving door Amazon-servers voor een bepaalde zone:

`aws route53 test-dns-answer --hosted-zone-id {{zone_id}} --record-name {{naam}} --record-type {{type}}`
