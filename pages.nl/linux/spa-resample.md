# spa-resample

> Resample een audiobestand met de PipeWire-resampler.
> Opmerking: Dit hulpprogramma is vooral bedoeld voor het testen en debuggen van de resampler.
> Meer informatie: <https://docs.pipewire.org/page_man_spa-resample_1.html>.

- Resample een audiobestand:

`spa-resample {{pad/naar/invoer.wav}} {{pad/naar/uitvoer.wav}}`

- Resample een audiobestand naar een specifieke samplefrequentie:

`spa-resample {{[-r|--rate]}} {{48000}} {{pad/naar/invoer.wav}} {{pad/naar/uitvoer.wav}}`

- Resample een audiobestand naar een specifiek formaat:

`spa-resample {{[-f|--format]}} {{s8|s16|s32|f32|f64}} {{pad/naar/invoer.wav}} {{pad/naar/uitvoer.wav}}`

- Resample een audiobestand met een specifieke kwaliteit (0 is laagst, 14 is hoogst):

`spa-resample {{[-q|--quality]}} {{0..14}} {{pad/naar/invoer.wav}} {{pad/naar/uitvoer.wav}}`

- Toon help:

`spa-resample -h`
