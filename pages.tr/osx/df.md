# df

> Dosya sistemlerinin disk alanı kullanımına genel bir bakış göster.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/df.1.html>.

- Tüm dosya sistemlerini ve disk kullanımlarını göster (512 baytlık birimlerle):

`df`

- Okunabilir ([h]uman-readable) birimler (1024'ün kuvvetlerine dayalı) kullan ve genel toplamı göster:

`df -h -c`

- Okunabilir ([H]uman-readable) birimler (1000'in kuvvetlerine dayalı) kullan:

`df {{[-H|--si]}}`

- Belirtilen dosyayı veya dizini içeren dosya sistemini göster:

`df {{yol/dosya_veya_dizin}}`

- Boş ve kullanılan [i]node sayısını, dosya sistemi türleriyle (t[Y]pes) birlikte göster:

`df -iY`

- Boyutları gösterirken [k]ibibayt (1024 bayt) birimlerini kullan:

`df -k`

- Bilgileri taşınabilir ([P]ortable) bir biçimde göster:

`df -P`
