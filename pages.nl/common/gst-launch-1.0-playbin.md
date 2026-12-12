# gst-launch-1.0 playbin

> Zelfstandige mediaspeler.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/playback/playbin.html>.

- Speel een lokaal bestand af:

`gst-launch-1.0 playbin uri=file:///{{pad/naar/bestand}}`

- Speel een bestand van internet af:

`gst-launch-1.0 playbin uri={{https://example.com/pad/naar/bestand}}`

- Speel track 4 van een cd af:

`gst-launch-1.0 playbin uri=cdda://4`

- Speel een dvd af in een schijfstation:

`gst-launch-1.0 playbin uri=dvd://`
