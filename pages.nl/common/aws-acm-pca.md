# aws acm-pca

> AWS Certificate Manager Private Certificate Authority.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/acm-pca/>.

- Maak een private certificeringsinstantie aan:

`aws acm-pca create-certificate-authority --certificate-authority-configuration {{ca_config}} --idempotency-token {{token}} --permanent-deletion-time-in-days {{aantal}}`

- Beschrijf een private certificeringsinstantie:

`aws acm-pca describe-certificate-authority --certificate-authority-arn {{ca_arn}}`

- Toon private certificeringsinstanties:

`aws acm-pca list-certificate-authorities`

- Werk een certificeringsinstantie bij:

`aws acm-pca update-certificate-authority --certificate-authority-arn {{ca_arn}} --certificate-authority-configuration {{ca_config}} --status {{status}}`

- Verwijder een private certificeringsinstantie:

`aws acm-pca delete-certificate-authority --certificate-authority-arn {{ca_arn}}`

- Geef een certificaat uit:

`aws acm-pca issue-certificate --certificate-authority-arn {{ca_arn}} --certificate-signing-request {{certificaataanvraag}} --signing-algorithm {{algoritme}} --validity {{geldigheid}}`

- Trek een certificaat in:

`aws acm-pca revoke-certificate --certificate-authority-arn {{ca_arn}} --certificate-serial {{seriële}} --reason {{reden}}`

- Toon certificaatdetails:

`aws acm-pca get-certificate --certificate-authority-arn {{ca_arn}} --certificate-arn {{cert_arn}}`
