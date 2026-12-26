# gh pr comment

> Bir GitHub çekme isteğine yorum ekle.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_pr_comment>.

- Mevcut dalın çekme isteğine yorum yap:

`gh pr comment {{[-b|--body]}} "{{Onaylıyorum}}"`

- Belirli bir çekme isteğine yorum yap:

`gh pr comment {{123}} {{[-b|--body]}} "{{Teşekkürler!}}"`

- Bir dosyadan yorum yap:

`gh pr comment {{123}} {{[-F|--body-file]}} {{yol/dosya.txt}}`

- Çok satırlı bir yorum yazmak için düzenleyiciyi aç:

`gh pr comment {{123}}`
