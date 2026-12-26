# npm audit

> Scan projectafhankelijkheden op bekende beveiligingskwetsbaarheden.
> Meer informatie: <https://docs.npmjs.com/cli/npm-audit/>.

- Scan de afhankelijkheden van het project op bekende kwetsbaarheden:

`npm audit`

- Los kwetsbaarheden in de afhankelijkheden van het project automatisch op:

`npm audit fix`

- Forceer een automatische oplossing voor afhankelijkheden met kwetsbaarheden:

`npm audit fix {{[-f|--force]}}`

- Werk het lockbestand bij zonder de map `node_modules` te wijzigen:

`npm audit fix --package-lock-only`

- Simuleer het herstelproces zonder wijzigingen aan te brengen:

`npm audit fix --dry-run`

- Toon de auditresultaten in JSON-formaat:

`npm audit --json`

- Configureer de audit zo dat deze alleen mislukt bij kwetsbaarheden boven een opgegeven ernst:

`npm audit --audit-level {{info|low|moderate|high|critical}}`
