# grub-install

> Installeer GRUB op een apparaat.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/grub.html#Installing-GRUB-using-grub_002dinstall>.

- Installeer GRUB op een BIOS-systeem:

`sudo grub-install {{pad/naar/apparaat}}`

- Installeer GRUB op een BIOS-systeem met opgave van de architectuur:

`sudo grub-install --target {{i386-pc}} {{pad/naar/apparaat}}`

- Installeer GRUB op een UEFI-systeem:

`sudo grub-install --efi-directory {{pad/naar/efi_map}}`

- Installeer GRUB op een UEFI-systeem met opgave van de architectuur en de tekst in het opstartmenu:

`sudo grub-install --target {{x86_64-efi}} --efi-directory {{pad/naar/efi_map}} --bootloader-id {{GRUB}}`

- Installeer GRUB met vooraf geladen specifieke modules:

`sudo grub-install --target {{x86_64-efi}} --efi-directory {{pad/naar/efi_map}} --modules "{{part_gpt part_msdos}}"`

- Toon de help:

`grub-install {{[-?|--help]}}`
