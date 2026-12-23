# bun why

> Leg uit waarom een pakket is geïnstalleerd door de afhankelijkheidsketen te tonen.
> Meer informatie: <https://bun.com/docs/pm/cli/why>.

- Leg uit waarom een specifiek pakket is geïnstalleerd:

`bun why {{pakketnaam}}`

- Leg uit waarom alle pakketten die overeenkomen met een patroon zijn geïnstalleerd:

`bun why "{{patroon}}"`

- Leg uit waarom pakketten van een specifieke organisatie zijn geïnstalleerd:

`bun why "@{{organisatie}}/*"`

- Toon alleen afhankelijkheden op het hoogste niveau:

`bun why {{pakketnaam}} --top`

- Beperk de diepte van de afhankelijkheidsboom:

`bun why {{pakketnaam}} --depth {{aantal}}`
