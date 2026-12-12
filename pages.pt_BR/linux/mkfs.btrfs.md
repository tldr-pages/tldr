# mkfs.btrfs

> Cria um sistema de arquivos BTRFS.
> O padrão é `raid1`, que especifica 2 cópias de um determinado bloco de dados espalhadas em 2 dispositivos diferentes.
> Mais informações: <https://btrfs.readthedocs.io/en/latest/mkfs.btrfs.html>.

- Cria um sistema de arquivos btrfs em uma partição vazia:

`sudo mkfs.btrfs {{/dev/sda1}}`

- Cria um sistema de arquivos btrfs em um único dispositivo:

`sudo mkfs.btrfs {{[-m|--metadata]}} single {{[-d|--data]}} single {{/dev/sda}}`

- Cria um sistema de arquivos btrfs em vários dispositivos com raid1:

`sudo mkfs.btrfs {{[-m|--metadata]}} raid1 {{[-d|--data]}} raid1 {{/dev/sda /dev/sdb /dev/sdc ...}}`

- Define um rótulo para o sistema de arquivos:

`sudo mkfs.btrfs {{[-L|--label]}} "{{rótulo}}" {{/dev/sda /dev/sdb ...}}`

- Sobrescreve sistema de arquivos, se algum for detectado:

`sudo mkfs.btrfs {{[-f|--force]}} {{/dev/sda}}`
