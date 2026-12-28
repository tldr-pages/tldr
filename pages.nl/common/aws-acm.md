# aws acm

> AWS Certificate Manager.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/acm/>.

- Importeer een certificaat:

`aws acm import-certificate --certificate-arn {{certificaat_arn}} --certificate {{certificaat}} --private-key {{privésleutel}} --certificate-chain {{certificaat_keten}}`

- Toon certificaten:

`aws acm list-certificates`

- Beschrijf een certificaat:

`aws acm describe-certificate --certificate-arn {{certificaat_arn}}`

- Vraag een certificaat aan:

`aws acm request-certificate --domain-name {{domein_naam}} --validation-method {{validatiemethode}}`

- Verwijder een certificaat:

`aws acm delete-certificate --certificate-arn {{certificaat_arn}}`

- Toon certificaatvalidaties:

`aws acm list-certificates --certificate-statuses {{status}}`

- Toon certificaatdetails:

`aws acm get-certificate --certificate-arn {{certificaat_arn}}`

- Werk certificaatopties bij:

`aws acm update-certificate-options --certificate-arn {{certificaat_arn}} --options {{opties}}`
