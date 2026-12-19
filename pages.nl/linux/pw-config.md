# pw-config

> Toon configuratiepaden en -secties die door de PipeWire-server en -clients worden gebruikt.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-config_1.html>.

- Toon alle configuratiebestanden die worden gebruikt:

`pw-config`

- Toon alle configuratiebestanden die door de PipeWire PulseAudio-server worden gebruikt:

`pw-config {{[-n|--name]}} pipewire-pulse.conf`

- Toon alle configuratiesecties die door de PipeWire PulseAudio-server worden gebruikt:

`pw-config {{[-n|--name]}} pipewire-pulse.conf list`

- Toon de `context.properties`-fragmenten die door de JACK-clients worden gebruikt:

`pw-config {{[-n|--name]}} jack.conf list context.properties`

- Toon de samengevoegde `context.properties` die door de JACK-clients worden gebruikt:

`pw-config {{[-n|--name]}} jack.conf merge context.properties`

- Toon de samengevoegde `context.modules` die door de PipeWire-server worden gebruikt en formatteer opnieuw:

`pw-config {{[-n|--name]}} pipewire.conf {{[-r|--recurse]}} merge context.modules`

- Toon de help:

`pw-config {{[-h|--help]}}`
