# VBoxManage

> Interface with VirtualBox.
> Includes all the functionality of the GUI and more.
> Some subcommands such as `startvm` have their own usage documentation.
> More information: <https://www.virtualbox.org/manual/ch08.html#vboxmanage-intro>.

- List all VirtualBox virtual machines:

`VBoxManage list vms`

- Show information about a particular virtual machine:

`VBoxManage showvminfo {{vm_name|uuid}}`

- Start a virtual machine:

`VBoxManage startvm {{vm_name|uuid}}`

- Start a virtual machine in headless mode:

`VBoxManage startvm {{vm_name|uuid}} --type headless`

- Shut down the virtual machine and save its current state:

`VBoxManage controlvm {{vm_name|uuid}} savestate`

- Shut down the virtual machine without saving its state:

`VBoxManage controlvm {{vm_name|uuid}} poweroff`

- Update VBox extension packs:

`VBoxManage extpack install --replace {{path/to/extension_pack.vbox-extpack}}`

- Display help:

`VBoxManage --help`
