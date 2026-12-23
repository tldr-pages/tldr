# pw-midi2record

> Neem MIDI 2.0-clips op via PipeWire.
> Opmerking: Dit commando is een alias van `pw-cat --record --midi-clip`.
> Zie ook: `pw-cat`, `pw-midi2play`, `pw-midirecord`.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-cat_1.html>.

- Neem een MIDI 2.0-clipbestand op van de standaardbron:

`pw-midi2record {{pad/naar/bestand.mid}}`

- Neem een MIDI-clip op en forceer het te gebruiken MIDI-formaat (standaard `ump`):

`pw-midi2record {{[-M|--force-midi]}} {{midi|ump}} {{pad/naar/bestand.mid}}`

- Toon de help:

`pw-midi2record {{[-h|--help]}}`
