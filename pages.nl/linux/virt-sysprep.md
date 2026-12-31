# virt-sysprep

> Reset, de-configureer of pas een virtuele-machine-image aan.
> Dit commando kan op een virtuele machine of direct op een schijfimage van een virtuele machine worden gebruikt.
> Opmerking: Mogelijk moet je `--connect URI` aan de commando's meegeven of de URI instellen in `$XDG_CONFIG_HOME/libvirt/libvirt.conf`.
> Meer informatie: <https://libguestfs.org/virt-sysprep.1.html>.

- Toon alle ondersteunde bewerkingen (standaard ingeschakelde bewerkingen zijn met sterretjes gemarkeerd):

`virt-sysprep --list-operations`

- Voer alleen de opgegeven bewerkingen uit:

`sudo virt-sysprep {{[-d|--domain]}} {{vm_naam}} --operations {{bewerking1,bewerking2,...}}`

- Verwijder gevoelige systeemgegevens uit een virtuele-machine-image (bewerkingen die als standaard zijn gemarkeerd):

`sudo virt-sysprep {{[-a|--add]}} {{pad/naar/image.qcow2}}`

- Simuleer het uitvoeren van alle ingeschakelde bewerkingen op een virtuele machine die op naam is opgegeven:

`sudo virt-sysprep {{[-d|--domain]}} {{vm_naam}} {{[-n|--dry-run]}}`

- Reset NetworkManager-netwerkconfiguraties, persistente MAC-koppelingen en de hostnaam om netwerkconflicten te voorkomen:

`sudo virt-sysprep {{[-d|--domain]}} {{vm_naam}} --operations machine-id,net-hwaddr,net-hostname,net-nmconn,customize --hostname {{nieuwe_hostnaam}}`

- Stel het root-wachtwoord voor een schijfimage in:

`sudo virt-sysprep {{[-a|--add]}} {{pad/naar/image.qcow2}} --operations customize --root-password password:{{nieuw_wachtwoord}}`

- Voeg een nieuwe gebruiker met een opgegeven wachtwoord toe en voeg deze toe aan de sudo-groep:

`sudo virt-sysprep {{[-a|--add]}} {{pad/naar/image.qcow2}} --run-command 'useradd -m {{gebruikersnaam}} && echo {{gebruikersnaam}}:{{wachtwoord}} | chpasswd && usermod -aG sudo {{gebruikersnaam}}'`

- Installeer specifieke pakket(ten) op een schijfimage (gebruik `--update` om alle geïnstalleerde pakketten naar de nieuwste versie te upgraden):

`sudo virt-sysprep {{[-a|--add]}} {{pad/naar/image.qcow2}} --operations customize --network --install {{pakketnaam1,pakketnaam2,...}}`
