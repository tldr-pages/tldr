# grub-bios-setup

> Stel een apparaat in om GRUB met een BIOS-configuratie te gebruiken.
> In de meeste gevallen kun je beter `grub-install` gebruiken in plaats van `grub-bios-setup`.
> Meer informatie: <https://manned.org/grub-bios-setup>.

- Stel een apparaat in om met GRUB op te starten:

`grub-bios-setup {{/dev/sdX}}`

- Installeer ook als er problemen worden gedetecteerd:

`grub-bios-setup {{[-f|--force]}} {{/dev/sdX}}`

- Installeer GRUB in een specifieke map:

`grub-bios-setup {{[-d|--directory]}} {{/boot/grub}} {{/dev/sdX}}`
