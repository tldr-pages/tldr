# systemd-notify

> Meld de servicemanager dat het opstarten is voltooid en andere statuswijzigingen van de daemon.
> Dit commando is nutteloos buiten systemd-servicescripts.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-notify.html>.

- Meld systemd dat de service zijn initialisatie heeft voltooid en volledig is gestart. Dit moet worden aangeroepen wanneer de service klaar is om inkomende verzoeken te accepteren:

`systemd-notify --booted`

- Geef systemd door dat de service klaar is om inkomende verbindingen af te handelen of zijn taken uit te voeren:

`systemd-notify --ready`

- Geef systemd een eigen statusbericht (deze informatie wordt getoond door `systemctl status`):

`systemd-notify --status "{{Voeg hier een eigen statusbericht toe...}}"`
