# gst-launch-1.0 libcamerasrc

> Lees frames van een libcamera-apparaat.
> Meer informatie: <https://libcamera.org/getting-started.html#using-gstreamer-plugin>.

- Bekijk video in een venster:

`gst-launch-1.0 libcamerasrc ! videoconvert ! autovideosink`

- Geef het apparaat op waarvan gelezen moet worden:

`gst-launch-1.0 libcamerasrc camera-name={{cameranaam}} ! {{videoconvert ! autovideosink}}`
