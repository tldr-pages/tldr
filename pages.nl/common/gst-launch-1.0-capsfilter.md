# gst-launch-1.0 capsfilter

> Filter de mogelijkheden (capabilities) van de pijplijn.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/coreelements/capsfilter.html>.

- Filter zodat alleen het grijswaardenformaat is toegestaan:

`gst-launch-1.0 {{videotestsrc}} ! capsfilter caps=video/x-raw,format=GRAY8 ! {{videoconvert ! autovideosink}}`

- Doe hetzelfde, maar in verkorte vorm:

`gst-launch-1.0 {{videotestsrc}} ! video/x-raw,format=GRAY8 ! {{videoconvert ! autovideosink}}`

- Beperk de videomogelijkheden tot specifieke afmetingen:

`gst-launch-1.0 {{videotestsrc}} ! video/x-raw,width={{640}},height={{480}} ! {{videoconvert ! autovideosink}}`

- Geef een specifieke framerate op:

`gst-launch-1.0 {{videotestsrc}} ! video/x-raw,framerate={{30}}/1 ! {{videoconvert ! autovideosink}}`
