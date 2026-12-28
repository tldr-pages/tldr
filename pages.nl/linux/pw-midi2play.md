# pw-midi2play

> Speel MIDI 2.0-clips af via PipeWire.
> Opmerking: Dit commando is een alias van `pw-cat --playback --midi-clip`.
> Zie ook: `pw-cat`, `pw-midi2record`, `pw-midiplay`.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-cat_1.html>.

- Speel een MIDI 2.0-clipbestand af op het standaarddoel:

`pw-midi2play {{pad/naar/bestand.mid}}`

- Speel een MIDI-clip af en forceer het te gebruiken MIDI-formaat (standaard `ump`):

`pw-midi2play {{[-M|--force-midi]}} {{midi|ump}} {{pad/naar/bestand.mid}}`

- Toon de help:

`pw-midi2play {{[-h|--help]}}`
