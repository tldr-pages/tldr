# gst-launch-1.0 pulsesrc

> Lees audiogegevens van een Pulseaudio-bron.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/pulseaudio/pulsesrc.html>.

- Luister naar de standaardmicrofoon:

`gst-launch-1.0 pulsesrc ! autoaudiosink`

- Geef de bron op naam op (kan een deel van de naam zijn):

`gst-launch-1.0 pulsesrc device="{{apparaatnaam}}" ! autoaudiosink`

- Neem de monitor van de standaardsink op:

`gst-launch-1.0 pulsesrc device=@DEFAULT_MONITOR@ ! {{opusenc}} ! {{oggmux}} ! filesink location={{pad/naar/bestand.ogg}}`
