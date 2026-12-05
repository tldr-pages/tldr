# tee

> Lê do `stdin` e escreve no `stdout` e em arquivos (ou comandos).
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html>.

- Copia o `stdin` para cada arquivo e também para o `stdout`:

`echo "exemplo" | tee {{caminho/para/arquivo}}`

- Acrescenta ao final dos arquivos informados, sem sobrescrevê-los:

`echo "exemplo" | tee {{[-a|--append]}} {{caminho/para/arquivo}}`

- Imprime o `stdin` no terminal e também o redireciona para outro programa para processamento adicional:

`echo "exemplo" | tee {{/dev/tty}} | {{xargs printf "[%s]"}}`

- Cria um diretório chamado "exemplo", conta o número de caracteres em "exemplo" e escreve "exemplo" no terminal:

`echo "exemplo" | tee >(xargs mkdir) >(wc {{[-c|--bytes]}})`
