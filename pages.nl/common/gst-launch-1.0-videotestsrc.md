# gst-launch-1.0 videotestsrc

> Genereer testvideogegevens.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/videotestsrc/index.html>.

- Genereer een video met SMPTE-kleurbalken:

`gst-launch-1.0 videotestsrc ! {{autovideosink}}`

- Bepaal welk type testvideo wordt gegenereerd:

`gst-launch-1.0 videotestsrc pattern={{smpte|snow|green|ball|circular|...}} ! {{autovideosink}}`
