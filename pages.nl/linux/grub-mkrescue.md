# grub-mkrescue

> Maak een opstartbare GRUB-image voor cd/usb/diskette.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/grub.html#Invoking-grub_002dmkrescue>.

- Maak een opstartbare ISO van de huidige map en sla deze op als `grub.iso`:

`grub-mkrescue --output {{grub.iso}} .`

- Maak een ISO met GRUB-bestanden uit een aangepaste map:

`grub-mkrescue --directory {{/usr/lib/grub/i386-pc}} --output {{grub.iso}} {{pad/naar/bron}}`

- Gebruik compressie voor GRUB-bestanden bij het bouwen van de image; met `no` wordt compressie uitgeschakeld:

`grub-mkrescue --compress {{no|xz|gz|lzo}} --output {{grub.iso}} {{pad/naar/bron}}`

- Schakel de GRUB-commandoregelinterface uit in de gegenereerde image:

`grub-mkrescue --disable-cli --output {{grub.iso}} {{pad/naar/bron}}`

- Laad specifieke GRUB-modules vooraf in de image:

`grub-mkrescue --modules "{{part_gpt iso9660}}" --output {{grub.iso}} {{pad/naar/bron}}`

- Geef extra opties rechtstreeks door aan `xorriso`:

`grub-mkrescue --output {{grub.iso}} -- {{-volid}} {{volumenaam}} {{pad/naar/bron}}`

- Toon de help:

`grub-mkrescue {{[-?|--help]}}`

- Toon de versie:

`grub-mkrescue --version`
