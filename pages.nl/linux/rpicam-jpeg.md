# rpicam-jpeg

> Maak en sla een JPEG-afbeelding op met een Raspberry Pi-camera.
> Meer informatie: <https://www.raspberrypi.com/documentation/computers/camera_software.html#rpicam-jpeg>.

- Maak een afbeelding en geef het bestand een naam:

`rpicam-jpeg {{[-o|--output]}} {{pad/naar/bestand.jpg}}`

- Maak een afbeelding met vaste afmetingen:

`rpicam-jpeg {{[-o|--output]}} {{pad/naar/bestand.jpg}} --width {{1920}} --height {{1080}}`

- Maak een afbeelding met een belichting van 20 milliseconden en een gain van 150%:

`rpicam-jpeg {{[-o|--output]}} {{pad/naar/bestand.jpg}} --shutter 20000 --gain 1.5`
