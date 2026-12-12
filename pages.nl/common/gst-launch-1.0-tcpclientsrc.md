# gst-launch-1.0 tcpclientsrc

> Ontvang gegevens van een server.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/tcp/tcpclientsrc.html>.

- Ontvang gegevens van een server op localhost:

`gst-launch-1.0 tcpclientsrc ! {{pijplijn}}`

- Ontvang gegevens van een server:

`gst-launch-1.0 tcpclientsrc host={{ip-adres_server}} ! {{pijplijn}}`
