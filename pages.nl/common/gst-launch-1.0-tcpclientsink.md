# gst-launch-1.0 tcpclientsink

> Stuur gegevens naar een server.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/tcp/tcpclientsink.html>.

- Stuur gegevens naar een server op localhost:

`gst-launch-1.0 {{pijplijn}} ! tcpclientsink`

- Stuur gegevens naar een server:

`gst-launch-1.0 {{pijplijn}} ! tcpclientsink host={{ip-adres_server}}`
