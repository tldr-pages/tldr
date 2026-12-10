# gst-launch-1.0 audiotestsrc

> Genereer eenvoudige audiosignalen.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/audiotestsrc/index.html>.

- Genereer en speel een sinusgolf af:

`gst-launch-1.0 audiotestsrc ! {{autoaudiosink}}`

- Bepaal welk type golf er gegenereerd wordt:

`gst-launch-1.0 audiotestsrc wave={{sine|square|saw|white-noise|pink-noise|ticks|...}} ! {{autoaudiosink}}`
