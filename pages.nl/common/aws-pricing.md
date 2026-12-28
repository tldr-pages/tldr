# aws pricing

> Bevraag services, producten en prijsinformatie van Amazon Web Services.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/pricing/>.

- Toon servicecodes van een specifieke regio:

`aws pricing describe-services --region {{us-east-1}}`

- Toon attributen voor een bepaalde servicecode in een specifieke regio:

`aws pricing describe-services --service-code {{AmazonEC2}} --region {{us-east-1}}`

- Toon prijsinformatie voor een servicecode in een specifieke regio:

`aws pricing get-products --service-code {{AmazonEC2}} --region {{us-east-1}}`

- Toon waarden van een specifiek attribuut voor een servicecode in een specifieke regio:

`aws pricing get-attribute-values --service-code {{AmazonEC2}} --attribute-name {{instanceType}} --region {{us-east-1}}`

- Toon prijsinformatie voor een servicecode met filters op instantietype en locatie:

`aws pricing get-products --service-code {{AmazonEC2}} --filters "{{Type=TERM_MATCH,Field=instanceType,Value=m5.xlarge}}" "{{Type=TERM_MATCH,Field=location,Value=US East (N. Virginia)}}" --region {{us-east-1}}`
