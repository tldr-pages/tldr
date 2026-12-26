# b4 send

> Verstuur een met `b4 prep` voorbereide patchserie naar een mailinglijst.
> Meer informatie: <https://b4.docs.kernel.org/en/latest/contributor/send.html>.

- Verstuur patches vanuit de huidige door prep bijgehouden branch:

`b4 send`

- Genereer de berichten om na te kijken zonder ze te versturen:

`b4 send {{[-o|--output-dir]}} {{pad/naar/map}}`

- Verstuur patches ter voorbeeld naar specifieke ontvangers zonder de serieversie te verhogen:

`b4 send --preview-to {{e-mailadres1 e-mailadres2 ...}}`

- Verstuur een eerder verzonden versie van de serie opnieuw:

`b4 send --resend {{versienummer}}`

- Simuleer het versturen van de patchserie zonder e-mail te verzenden:

`b4 send {{[-d|--dry-run]}}`
