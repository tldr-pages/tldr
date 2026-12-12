# grub-file

> Controleer of een bestand van een opstartbaar imagetype is.
> Meer informatie: <https://manned.org/grub-file>.

- Controleer of een bestand een ARM-EFI-image is:

`grub-file --is-arm-efi {{pad/naar/bestand}}`

- Controleer of een bestand een i386-EFI-image is:

`grub-file --is-i386-efi {{pad/naar/bestand}}`

- Controleer of een bestand een x86_64-EFI-image is:

`grub-file --is-x86_64-efi {{pad/naar/bestand}}`

- Controleer of een bestand een ARM-image (Linux-kernel) is:

`grub-file --is-arm-linux {{pad/naar/bestand}}`

- Controleer of een bestand een x86-image (Linux-kernel) is:

`grub-file --is-x86-linux {{pad/naar/bestand}}`

- Controleer of een bestand een x86_64-XNU-image (macOS-kernel) is:

`grub-file --is-x86_64-xnu {{pad/naar/bestand}}`
