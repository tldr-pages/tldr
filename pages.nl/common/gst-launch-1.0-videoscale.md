# gst-launch-1.0 videoscale

> Wijzig de grootte van videoframes.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/videoconvertscale/videoscale.html>.

- Schaal de video zodat deze past bij de mogelijkheden van zowel invoer als uitvoer:

`gst-launch-1.0 {{videotestsrc}} ! videoscale ! {{autovideosink}}`

- Schaal de video naar een willekeurige resolutie:

`gst-launch-1.0 {{videotestsrc}} ! videoscale ! video/x-raw,width={{breedte}},height={{hoogte}} ! {{autovideosink}}`
