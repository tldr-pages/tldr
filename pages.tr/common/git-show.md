# git show

> Çeşitli Git nesnelerini (commit'ler, etiketler vs.) görüntüle.
> Daha fazla bilgi için: <https://git-scm.com/docs/git-show>.

- Son commit'e dair bilgi (değer, mesaj, değişimler ve öbür metaveriler) göster:

`git show`

- Belirtilen commit, etiket ya da dala dair bilgi göster (son commit için `HEAD` gibi):

`git show {{commit|etiket|dal_ismi}}`

- Yalnızca eklenen, yeniden adlandırılan veya silinen dosyaların listesini göster:

`git show --summary {{commit}}`

- Satırları karşılaştırırken boşlukları yok say:

`git show {{[-w|--ignore-all-space]}}`

- Commit'in mesajını diff çıktısını önleyerek tek satırda göster:

`git show --oneline {{[-s|--no-patch]}} {{commit}}`

- Değiştirilen dosyalar için diff istatistiklerini (eklenen ve silinen satırlar gibi) göster:

`git show --stat {{commit}}`

- Bir commit'te değiştirilen tüm dosyaların (değiştirilen, eklenen ve silinen) sade bir listesini göster:

`git show --name-only {{commit}}`

- Bir dosyanın belirtilen sürümdeki (örneğin dal, etiket veya commit) içeriğini göster:

`git show {{sürüm}}:{{yol/dosya}}`
