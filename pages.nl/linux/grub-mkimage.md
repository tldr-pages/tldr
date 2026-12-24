# grub-mkimage

> Maak een opstartbare GRUB-image.
> Meer informatie: <https://man.archlinux.org/man/grub-mkimage.1>.

- Maak een GRUB-image voor een UEFI-systeem, inclusief specifieke modules:

`grub-mkimage {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{pad/naar/grub.efi}} {{part_gpt ext2}}`

- Maak een core-image voor een BIOS-systeem, inclusief de opgegeven modules:

`grub-mkimage {{[-O|--format]}} {{i386-pc}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{pad/naar/core.img}} {{biosdisk part_msdos ext2}}`

- Sluit een configuratiebestand in de image in:

`grub-mkimage {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-c|--config]}} {{pad/naar/ingebed.cfg}} {{[-o|--output]}} {{pad/naar/grub.efi}} {{part_gpt ext2}}`

- Gebruik GRUB-images en -modules uit een specifieke map:

`grub-mkimage {{[-d|--directory]}} {{/usr/lib/grub/x86_64-efi}} {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{pad/naar/grub.efi}} {{part_gpt ext2}}`

- Toon uitgebreide berichten tijdens het maken van de image:

`grub-mkimage {{[-v|--verbose]}} {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{pad/naar/grub.efi}} {{part_gpt ext2}}`

- Toon de help:

`grub-mkimage {{[-?|--help]}}`

- Toon de versie:

`grub-mkimage {{[-V|--version]}}`
