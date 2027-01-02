# grub-set-default

> Stel het standaardopstartitem voor GRUB in.
> Meer informatie: <https://manned.org/grub-set-default>.

- Stel het standaardopstartitem in op een itemnummer, naam of identifier:

`sudo grub-set-default {{itemnummer}}`

- Stel het standaardopstartitem in op een itemnummer, naam of identifier voor een alternatieve bootmap:

`sudo grub-set-default --boot-directory /{{pad/naar/boot_map}} {{itemnummer}}`
