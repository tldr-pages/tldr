# git ls-tree

> Bir ağaç nesnesinin içeriklerini sırala.
> Daha fazla bilgi için: <https://git-scm.com/docs/git-ls-tree>.

- Bir daldaki ağacın içeriklerini sırala:

`git ls-tree {{dal_ismi}}`

- Bir commit üstündeki ağacın içeriklerini alt ağaçların içine de inerek sırala:

`git ls-tree -r {{commit_değeri}}`

- Bir commit üstündeki ağacın yalnızca dosya isimlerini göster:

`git ls-tree --name-only {{commit_değeri}}`

- Mevcut dalın HEAD'indeki dosya isimlerini ağaç yapısında yazdır (Not: `tree --fromfile` Windows'ta desteklenmez):

`git ls-tree -r --name-only HEAD | tree --fromfile`
