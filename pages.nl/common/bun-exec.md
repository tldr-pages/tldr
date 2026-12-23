# bun exec

> Voer shellcommando's of scriptbestanden uit met de runtime van Bun.
> Opmerking: Vergeet bij uitvoeren vanuit een shell niet om aanhalingstekens te escapen.
> Meer informatie: <https://bun.com/docs/runtime/shell>.

- Voer een eenvoudig commando uit:

`bun exec "{{echo hello}}"`

- Voer een commando met vlaggen uit:

`bun exec "{{ls -la}}"`

- Voer een commando met aanhalingstekens uit:

`bun exec "{{echo \"hello friends\"}}"`

- Voer een samengesteld shellcommando uit:

`bun exec "{{mkdir test && cd test}}"`

- Voer een scriptbestand uit:

`bun exec {{pad/naar/script}}`
