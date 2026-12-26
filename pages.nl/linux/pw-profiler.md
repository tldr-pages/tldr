# pw-profiler

> Profileer een lokale of externe instantie.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-profiler_1.html>.

- Profileer de standaardinstantie en log naar `profile.log` (er worden ook `gnuplot`-bestanden en een HTML-bestand voor het visualiseren van de resultaten gegenereerd):

`pw-profiler`

- Wijzig het uitvoerbestand van het log:

`pw-profiler {{[-o|--output]}} {{pad/naar/bestand.log}}`

- Profileer een externe instantie:

`pw-profiler {{[-r|--remote]}} {{remote_naam}}`

- Toon de help:

`pw-profiler {{[-h|--help]}}`
