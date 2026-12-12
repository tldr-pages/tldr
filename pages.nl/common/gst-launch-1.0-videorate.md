# gst-launch-1.0 videorate

> Normaliseer de framerate van de invoer.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/videorate/index.html>.

- Normaliseer de framerate en pas nieuwe tijdstempels toe:

`gst-launch-1.0 {{videotestsrc}} ! videorate ! {{autovideosink}}`

- Normaliseer de framerate naar 60 frames per seconde:

`gst-launch-1.0 {{videotestsrc}} ! videorate ! video/x-raw,framerate=60/1 ! {{autovideosink}}`
