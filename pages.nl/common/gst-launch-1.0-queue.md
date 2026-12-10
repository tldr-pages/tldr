# gst-launch-1.0 queue

> Verdeel de pijplijn over meerdere threads en buffer gegevens.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/coreelements/queue.html>.

- Verdeel een pijplijn over meerdere threads, zodat één blokkerend element de rest niet blokkeert:

`gst-launch-1.0 {{videotestsrc}} ! queue ! {{autovideosink}}`
