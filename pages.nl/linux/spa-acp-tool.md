# spa-acp-tool

> Debug het proberen van ALSA-kaartprofielen zonder PipeWire te draaien.
> Meer informatie: <https://docs.pipewire.org/page_man_spa-acp-tool_1.html>.

- Toon alle ALSA-objecten:

`spa-acp-tool {{[l|list]}}`

- Probeer een specifieke ALSA-kaart op ID:

`spa-acp-tool {{[c|card]}} {{kaart_id}}`

- Toon de beschikbare ALSA-profielen van een kaart:

`spa-acp-tool {{[lpr|list-profiles]}} {{kaart_id}}`

- Stel het actieve ALSA-profiel in op ID:

`spa-acp-tool {{[spr|set-profile]}} {{profiel_id}}`

- Toon de beschikbare apparaten van een kaart:

`spa-acp-tool {{[ld|list-devices]}} {{kaart_id}}`

- Haal het volume van een apparaat op:

`spa-acp-tool {{[gv|get-volume]}} {{apparaat_id}}`

- Stel het volume van een apparaat in:

`spa-acp-tool {{[v|set-volume]}} {{apparaat_id}} {{volumeniveau}}`

- Schakel de dempstatus van een apparaat om:

`spa-acp-tool {{[m|toggle-mute]}} {{apparaat_id}}`
