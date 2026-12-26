# aws ses

> CLI voor AWS Simple Email Service.
> Cloud-e-mailservice voor inkomende en uitgaande e-mail op grote schaal.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ses/>.

- Maak een nieuwe receipt rule set aan:

`aws ses create-receipt-rule-set --rule-set-name {{regel_set_naam}} --generate-cli-skeleton`

- Beschrijf de actieve receipt rule set:

`aws ses describe-active-receipt-rule-set --generate-cli-skeleton`

- Beschrijf een specifieke receipt rule:

`aws ses describe-receipt-rule --rule-set-name {{regel_set_naam}} --rule-name {{regel_naam}} --generate-cli-skeleton`

- Toon alle receipt rule sets:

`aws ses list-receipt-rule-sets --starting-token {{token_tekenreeks}} --max-items {{geheel_getal}} --generate-cli-skeleton`

- Verwijder een specifieke receipt rule set (de momenteel actieve rule set kan niet worden verwijderd):

`aws ses delete-receipt-rule-set --rule-set-name {{regel_set_naam}} --generate-cli-skeleton`

- Verwijder een specifieke receipt rule:

`aws ses delete-receipt-rule --rule-set-name {{regel_set_naam}} --rule-name {{regel_naam}} --generate-cli-skeleton`

- Verstuur een e-mail:

`aws ses send-email --from {{van_adres}} --destination "ToAddresses={{adressen}}" --message "Subject={Data={{onderwerp_tekst}},Charset=utf8},Body={Text={Data={{inhoud_tekst}},Charset=utf8},Html={Data={{bericht_inhoud_met_html}},Charset=utf8\}\}"`

- Toon de help voor een specifiek SES-subcommando:

`aws ses {{subcommand}} help`
