# virt-install

> Maak virtuele machines aan met libvirt en begin met de installatie van het besturingssysteem.
> Opmerking: Mogelijk moet je `--connect URI` aan de commando's meegeven of de URI instellen in `$XDG_CONFIG_HOME/libvirt/libvirt.conf`.
> Meer informatie: <https://manned.org/virt-install>.

- Maak een virtuele machine aan met 1 GB RAM en 12 GB opslag en start een Debian-installatie:

`virt-install {{[-n|--name]}} {{vm_naam}} --memory 1024 --disk path={{pad/naar/image.qcow2}},size=12 {{[-c|--cdrom]}} {{pad/naar/debian.iso}}`

- Maak een x86-64, KVM-versnelde, UEFI-gebaseerde virtuele machine aan met de Q35-chipset, 4 GiB RAM, 16 GiB RAW-opslag en start een Fedora-installatie:

`virt-install {{[-n|--name]}} {{vm_naam}} --arch x86_64 --virt-type kvm --machine q35 --boot uefi --memory 4096 --disk path={{pad/naar/image.raw}},size=16 {{[-c|--cdrom]}} {{pad/naar/fedora.iso}}`

- Maak een schijfloze live virtuele machine aan zonder geëmuleerd geluidsapparaat of USB-controller. Start geen installatie en maak niet automatisch verbinding met de console, maar koppel er een cd-rom aan (handig bij gebruik van een live-cd zoals Tails):

`virt-install {{[-n|--name]}} {{vm_naam}} --memory {{512}} --disk {{none}} --controller {{type=usb,model=none}} --sound {{none}} --autoconsole {{none}} --install {{no_install=yes}} {{[-c|--cdrom]}} {{pad/naar/tails.iso}}`

- Maak een virtuele machine aan met 16 GiB RAM, 250 GiB opslag, 8 kernen met hyperthreading, een specifieke CPU-topologie en een CPU-model dat de meeste kenmerken met de host-CPU deelt:

`virt-install {{[-n|--name]}} {{vm_naam}} --cpu {{host-model}},topology.sockets=1,topology.cores=4,topology.threads=2 --memory 16384 --disk path={{pad/naar/image.qcow2}},size=250 {{[-c|--cdrom]}} {{pad/naar/debian.iso}}`

- Maak een virtuele machine aan en start een geautomatiseerde kickstart-uitrol op basis van Fedora 43 met uitsluitend externe bronnen (geen ISO nodig):

`virt-install {{[-n|--name]}} {{vm_naam}} --memory {{2048}} --disk path={{pad/naar/image.qcow2}},size={{20}} {{[-l|--location]}} {{https://download.fedoraproject.org/pub/fedora/linux/releases/43/Everything/x86_64/os/}} {{[-x|--extra-args]}} "{{inst.ks=https://example.com/path/to/kickstart.ks}}"`
