# gst-launch-1.0 videoconvert

> Converteer tussen onbewerkte (raw) videopixelformaten.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/videoconvertscale/videoconvert.html>.

- Converteer het pixelformaat zodat het compatibel is met de uitvoer:

`gst-launch-1.0 {{videotestsrc}} ! videoconvert ! {{autovideosink}}`
