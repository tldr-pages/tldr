# aplay

> Konsolowy odtwarzacz dźwięku dla sterownika dźwiękowego ALSA.
> Więcej informacji: <https://manned.org/aplay>.

- Odtwórz określony plik (częstotliwość próbkowania, ilość bitów, itd. będą określane automatycznie na podstawie formatu):

`aplay {{ścieżka/do/pliku}}`

- Odtwórz pierwsze 10 sekund określonego pliku z częstotliwością 2500 Hz:

`aplay {{[-d|--duration]}} 10 {{[-r|--rate]}} 2500 {{ścieżka/do/pliku}}`

- Odtwórz surowy plik jako plik Mu-Law `.au`, 22050 Hz, mono, 8-bit:

`aplay {{[-c|--channels]}} 1 {{[-t|--file-type]}} raw {{[-r|--rate]}} 22050 {{[-f|--format]}} mu_law {{ścieżka/do/pliku}}`
