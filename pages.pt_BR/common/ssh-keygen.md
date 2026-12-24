# ssh-keygen

> Gera chaves SSH usadas para autenticação, logins sem senha e outras finalidades.
> Veja também: `ssh-copy-id`.
> Mais informações: <https://man.openbsd.org/ssh-keygen>.

- Gera uma chave interativamente:

`ssh-keygen`

- Gera uma chave ed25519 com 32 rounds de função de derivação de chave e salva a chave em um arquivo específico:

`ssh-keygen -f {{~/.ssh/nome_do_arquivo}} -t ed25519 -a 32`

- Gera uma chave RSA de 4096 bits com um comentário de email:

`ssh-keygen -t rsa -b 4096 -C "{{comentário|email}}"`

- Remove as chaves de um servidor do arquivo known_hosts (útil quando um servidor conhecido tem uma nova chave):

`ssh-keygen -R {{servidor_remoto}}`

- Obtém a impressão digital de uma chave em MD5 Hex:

`ssh-keygen -f {{~/.ssh/nome_do_arquivo}} -l -E md5`

- Altera a senha de uma chave:

`ssh-keygen -f {{~/.ssh/nome_do_arquivo}} -p`

- Altera o tipo de formato da chave (por exemplo, de formato OPENSSH para PEM), o arquivo será reescrito no local:

`ssh-keygen -f {{~/.ssh/chave_privada_OpenSSH}} -p -m PEM`

- Obtém a chave pública a partir da chave secreta:

`ssh-keygen -f {{~/.ssh/chave_privada_OpenSSH}} -y`
