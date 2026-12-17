# mkfs.exfat

> Cria um sistema de arquivos exfat dentro de uma partição.
> Mais informações: <https://manned.org/mkfs.exfat>.

- Cria um sistema de arquivos exfat dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.exfat {{/dev/sdb1}}`

- Cria um sistema de arquivos exfat com um rótulo de volume:

`sudo mkfs.exfat {{[-L|--volume-label]}} {{rotulo_de_volume}} {{/dev/sdb1}}`

- Cria um sistema de arquivos exfat com um ID de volume:

`sudo mkfs.exfat {{[-U|--volume-guid]}} {{id_de_volume}} {{/dev/sdb1}}`
