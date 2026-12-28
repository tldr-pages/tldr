# btop

> Ein Ressourcenmonitor, der Informationen zu CPU, Arbeitsspeicher, Festplatten, Netzwerk und Prozessen anzeigt.
> Eine C++-Version von `bpytop`.
> Siehe auch: `btm`, `glances`, `atop`, `htop`, `top`, `sensors`.
> Weitere Informationen: <https://github.com/aristocratos/btop#command-line-options>.

- Starte `btop`:

`btop`

- Starte `btop` mit dem angegebenen Einstellungs-Preset:

`btop {{[-p|--preset]}} {{0..9}}`

- Starte `btop` im TTY-Modus mit 16 Farben und TTY-freundlichen Grafiksymbolen:

`btop {{[-t|--tty]}}`

- Starte `btop` im 256-Farben-Modus statt im 24-Bit-Farbmodus:

`btop {{[-l|--low-color]}}`

- Setze das Aktualisierungsintervall auf 500 Millisekunden:

`btop {{[-u|--update]}} 500`

- Beende `btop`:

`<q>`

- Zeige die Hilfe an:

`btop {{[-h|--help]}}`
