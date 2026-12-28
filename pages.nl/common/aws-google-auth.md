# aws-google-auth

> Verkrijg tijdelijke AWS-inloggegevens (STS) met Google Apps als federatieve (Single Sign-On) provider.
> Meer informatie: <https://github.com/cevoaustralia/aws-google-auth>.

- Log in met Google SSO met de opgegeven IDP- en SP-identifiers en stel de geldigheid van de inloggegevens in op één uur:

`aws-google-auth {{[-u|--username]}} {{example@example.com}} {{[-I|--idp-id]}} {{$GOOGLE_IDP_ID}} {{[-S|--sp-id]}} {{$GOOGLE_SP_ID}} {{[-d|--duration]}} {{3600}}`

- Log in en vraag welke rol gebruikt moet worden (voor het geval er meerdere SAML-rollen beschikbaar zijn):

`aws-google-auth {{[-u|--username]}} {{example@example.com}} {{[-I|--idp-id]}} {{$GOOGLE_IDP_ID}} {{[-S|--sp-id]}} {{$GOOGLE_SP_ID}} {{[-d|--duration]}} {{3600}} {{[-a|--ask-role]}}`

- Los aliassen voor AWS-accounts op:

`aws-google-auth {{[-u|--username]}} {{example@example.com}} {{[-I|--idp-id]}} {{$GOOGLE_IDP_ID}} {{[-S|--sp-id]}} {{$GOOGLE_SP_ID}} {{[-d|--duration]}} {{3600}} {{[-a|--ask-role]}} --resolve-aliases`

- Toon de help:

`aws-google-auth {{[-h|--help]}}`
