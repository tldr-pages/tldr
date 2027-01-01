# aplay

> Command-line Musik Player für den ALSA-Soundkarten-Treiber.
> Weitere Informationen: <https://manned.org/aplay>.

- Spiele eine bestimmte Datei (Abtastrate, Bittiefe, etc. werden automatisch für das Dateiformat erkannt):

`aplay {{pfad/zu/datei}}`

- Spiele die ersten 10 Sekunden einer bestimmten Datei mit 2500 Hz:

`aplay {{[-d|--duration]}} 10 {{[-r|--rate]}} 2500 {{pfad/zu/datei}}`

- Spiele die rohe Datei mit 22050 Hz, mono, 8-bit, als Mu-Lw `.au` Datei:

`aplay {{[-c|--channels]}} 1 {{[-t|--file-type]}} raw {{[-r|--rate]}} 22050 {{[-f|--format]}} mu_law {{pfad/zu/datei}}`
