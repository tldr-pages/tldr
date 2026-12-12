# grub-mkstandalone

> Genereer een zelfstandige GRUB-image met alle modules (en optioneel bestanden zoals grub.cfg) in een geheugenschijf.
> Meer informatie: <https://man.archlinux.org/man/grub-mkstandalone.1>.

- Maak een zelfstandige GRUB-image voor een UEFI-systeem en sluit een configuratiebestand in:

`grub-mkstandalone {{[-O|--format]}} {{x86_64-efi}} {{[-o|--output]}} {{pad/naar/grub.efi}} "boot/grub/grub.cfg={{pad/naar/grub.cfg}}"`

- Laad specifieke modules vooraf:

`grub-mkstandalone {{[-O|--format]}} {{x86_64-efi}} --modules "{{part_gpt ext2}}" --output {{pad/naar/grub.efi}} "boot/grub/grub.cfg={{pad/naar/grub.cfg}}"`

- Toon uitgebreide berichten tijdens het maken van de image:

`grub-mkstandalone {{[-v|--verbose]}} {{[-O|--format]}} {{x86_64-efi}} {{[-o|--output]}} {{pad/naar/grub.efi}} "boot/grub/grub.cfg={{pad/naar/grub.cfg}}"`

- Toon de help:

`grub-mkstandalone {{[-?|--help]}}`

- Toon de versie:

`grub-mkstandalone {{[-V|--version]}}`
