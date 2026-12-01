# chown

> Muda o usuário e o grupo donos de arquivos e diretórios.
> Veja também: `chgrp`.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/chown-invocation.html>.

- Muda o usuário dono de um arquivo/diretório:

`sudo chown {{usuario}} {{caminho/para/arquivo_ou_diretorio}}`

- Muda o usuário e o grupo donos de um arquivo/diretório:

`sudo chown {{usuario}}:{{grupo}} {{caminho/para/arquivo_ou_diretorio}}`

- Muda o usuário e o grupo donos para que ambos tenham o nome `usuario`:

`sudo chown {{usuario}}: {{caminho/para/arquivo_ou_diretorio}}`

- Muda o grupo de um arquivo para um grupo ao qual o usuário atual pertence:

`chown :{{grupo}} {{caminho/para/arquivo_ou_diretorio}}`

- Muda recursivamente o dono de um diretório e de seu conteúdo:

`sudo chown {{[-R|--recursive]}} {{usuario}} {{caminho/para/diretorio}}`

- Muda o dono de um link simbólico:

`sudo chown {{[-h|--no-dereference]}} {{usuario}} {{caminho/para/link_simbolico}}`

- Muda o dono de um arquivo/diretório para ficar igual ao de um arquivo de referência:

`sudo chown --reference {{caminho/para/arquivo_de_referencia}} {{caminho/para/arquivo_ou_diretorio}}`
