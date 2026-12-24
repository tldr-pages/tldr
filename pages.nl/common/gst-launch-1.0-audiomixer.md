# gst-launch-1.0 audiomixer

> Meng audiostreams samen.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/audiomixer/audiomixer.html>.

- Meng twee audiostreams samen:

`gst-launch-1.0 {{audiotestsrc}} ! {{elementnaam}}. {{audiotestsrc}} ! {{elementnaam}}. audiomixer name={{elementnaam}} ! {{fakesink}}`
