# rpicam-still

> Maak en sla een foto op met een Raspberry Pi-camera, met verouderde functies die in `rpicam-jpeg` ontbreken.
> Meer informatie: <https://www.raspberrypi.com/documentation/computers/camera_software.html#rpicam-still>.

- Maak een foto met een andere codering:

`rpicam-still {{[-e|--encoding]}} {{bmp|png|rgb|yuv420}} {{[-o|--output]}} {{pad/naar/bestand.ext}}`

- Maak een ruwe afbeelding:

`rpicam-still {{[-r|--raw]}} {{[-o|--output]}} {{pad/naar/bestand.jpg}}`

- Maak een afbeelding met een belichting van 100 milliseconden:

`rpicam-still {{[-o|--output]}} {{pad/naar/bestand.jpg}} --shutter 100000`
