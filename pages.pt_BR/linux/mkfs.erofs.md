# mkfs.erofs

> Cria um sistema de arquivos EROFS em uma imagem.
> Mais informações: <https://manned.org/mkfs.erofs>.

- Cria um sistema de arquivos EROFS a partir da pasta root:

`mkfs.erofs imagem.erofs root/`

- Cria uma imagem EROFS com um UUID específico:

`mkfs.erofs -U {{uuid_escolhido}} imagem.erofs root/`

- Cria uma imagem EROFS compactada:

`mkfs.erofs -zlz4hc imagem.erofs root/`

- Cria uma imagem EROFS em que todos os arquivos pertencem ao root:

`mkfs.erofs --all-root imagem.erofs root/`
