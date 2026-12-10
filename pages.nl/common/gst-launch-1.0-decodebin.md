# gst-launch-1.0 decodebin

> Decodeer gegevens automatisch.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/playback/decodebin.html>.

- Decodeer gegevens naar een onbewerkt (raw) formaat:

`gst-launch-1.0 {{videotestsrc}} ! decodebin ! {{fakesink}}`
