# pw-loopback

> Maak loopback-apparaten aan in PipeWire.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-loopback_1.html>.

- Maak een loopback-apparaat aan met het standaard loopback-gedrag:

`pw-loopback`

- Maak een loopback-apparaat aan dat automatisch verbindt met de luidsprekers:

`pw-loopback {{[-i|--capture-props]}} '{{media.class=Audio/Sink}}'`

- Maak een loopback-apparaat aan dat automatisch verbindt met de microfoon:

`pw-loopback {{[-o|--playback-props]}} '{{media.class=Audio/Source}}'`

- Maak een dummy-loopback-apparaat aan dat niet automatisch met iets verbindt:

`pw-loopback {{[-i|--capture-props]}} '{{media.class=Audio/Sink}}' {{[-o|--playback-props]}} '{{media.class=Audio/Source}}'`

- Forceer dat de nodes specifieke poorten hebben:

`pw-loopback {{[-m|--channel-map]}} '[{{FL FR}}]'`

- Maak een loopback-apparaat aan dat automatisch verbindt met de luidsprekers en het linker- en rechterkanaal tussen sink en source verwisselt:

`pw-loopback {{[-i|--capture-props]}} '{{media.class=Audio/Sink audio.position=[FL FR]}}' {{[-o|--playback-props]}} '{{audio.position=[FR FL]}}'`

- Maak een loopback-apparaat aan dat automatisch verbindt met de microfoon en het linker- en rechterkanaal tussen sink en source verwisselt:

`pw-loopback {{[-i|--capture-props]}} '{{audio.position=[FR FL]}}' {{[-o|--playback-props]}} '{{media.class=Audio/Source audio.position=[FL FR]}}'`

- Geef de loopback-node een naam:

`pw-loopback {{[-n|--name]}} "{{node_naam}}"`
