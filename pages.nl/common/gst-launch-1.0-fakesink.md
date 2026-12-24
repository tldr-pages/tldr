# gst-launch-1.0 fakesink

> Dummy-sink die alles opslokt.
> Handig om te testen welk deel van een pijplijn faalt.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/coreelements/fakesink.html>.

- Verwerk gegevens uit een pijplijn zonder ze weer te geven:

`gst-launch-1.0 {{videotestsrc}} ! fakesink`

- Toon informatie over de ontvangen gegevens:

`gst-launch-1.0 {{[-v|--verbose]}} {{videotestsrc}} ! fakesink silent=false`
