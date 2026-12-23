# systemd-dissect

> Inspecteer en werk met bestandssysteem-OS-schijfimages, in het bijzonder Discoverable Disk Images (DDI's).
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-dissect.html>.

- Toon algemene imageinformatie over de OS-image:

`systemd-dissect {{pad/naar/image.raw}}`

- Koppel een OS-image aan:

`systemd-dissect {{[-m|--mount]}} {{pad/naar/image.raw}} {{/mnt/image}}`

- Koppel een OS-image af:

`systemd-dissect {{[-u|--umount]}} {{/mnt/image}}`

- Toon bestanden in een image:

`systemd-dissect {{[-l|--list]}} {{pad/naar/image.raw}}`

- Koppel een OS-image aan een automatisch toegewezen loopback-blokapparaat en toon het pad ervan:

`systemd-dissect --attach {{pad/naar/image.raw}}`

- Ontkoppel een OS-image van een loopback-blokapparaat:

`systemd-dissect --detach {{pad/naar/apparaat}}`
