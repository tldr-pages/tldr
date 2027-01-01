# grub-reboot

> Stel het standaardopstartitem voor GRUB in, alleen voor de volgende keer opstarten.
> Meer informatie: <https://manned.org/grub-reboot>.

- Stel het standaardopstartitem in op een itemnummer, naam of identifier voor de volgende keer opstarten:

`sudo grub-reboot {{itemnummer}}`

- Stel het standaardopstartitem in op een itemnummer, naam of identifier voor een alternatieve bootmap voor de volgende keer opstarten:

`sudo grub-reboot --boot-directory /{{pad/naar/boot_map}} {{itemnummer}}`
