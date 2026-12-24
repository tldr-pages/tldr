# bun audit

> Controleer geïnstalleerde pakketten op bekende beveiligingslekken.
> Meer informatie: <https://bun.com/docs/pm/cli/audit>.

- Controleer alle afhankelijkheden in een project met een `bun.lock`-bestand:

`bun audit`

- Toon alleen kwetsbaarheden op of boven een specifiek ernstniveau:

`bun audit --audit-level {{low|moderate|high|critical}}`

- Controleer alleen productieafhankelijkheden:

`bun audit --prod`

- Negeer een specifiek CVE-ID:

`bun audit --ignore {{CVE-XXXX-YYYY}}`

- Toon het ruwe JSON-rapport:

`bun audit --json`
