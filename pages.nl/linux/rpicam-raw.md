# rpicam-raw

> Neem een ruwe video op met een Raspberry Pi-camera.
> Meer informatie: <https://www.raspberrypi.com/documentation/computers/camera_software.html#rpicam-raw>.

- Neem een video op gedurende een bepaald aantal milliseconden:

`rpicam-raw {{[-t|--timeout]}} {{2000}} {{[-o|--output]}} {{pad/naar/bestand.raw}}`

- Wijzig de videoafmetingen en de framerate:

`rpicam-raw {{[-t|--timeout]}} {{5000}} --width {{4056}} --height {{3040}} {{[-o|--output]}} {{pad/naar/bestand.raw}} --framerate {{8}}`
