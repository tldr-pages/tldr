# git rm

> Dosyaları dizin indeksinden ve yerel dosya sisteminden sil.
> Daha fazla bilgi için: <https://git-scm.com/docs/git-rm>.

- Dosyayı dizin indeksinden ve dosya sisteminden sil:

`git rm {{yol/dosya}}`

- Dizini özyinelemeli olarak ([r]ecursive) sil:

`git rm -r {{yol/dizin}}`

- Dizin indeksinden dosyayı sil lakin yerelde dosyaya dokunma:

`git rm --cached {{yol/dosya}}`

- Depoyu yalnızca `.git` dizinine indirge:

`git rm -r .`
