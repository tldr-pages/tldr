# du

> Disk kullanımı: dosyaların ve dizinlerin kapladığı alanı tahmin et ve özetle.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/du.1.html>.

- Bir dizinin ve tüm alt dizinlerinin boyutlarını verilen birimde (KiB/MiB/GiB) listele:

`du -{{k|m|g}} {{yol/dizin}}`

- Bir dizinin ve tüm alt dizinlerinin boyutlarını okunabilir biçimde (yani her boyut için uygun birimi otomatik seçerek) listele:

`du -h {{yol/dizin}}`

- Tek bir dizinin boyutunu okunabilir birimlerle göster:

`du -sh {{yol/dizin}}`

- Bir dizinin ve içindeki tüm dosya ve dizinlerin boyutlarını okunabilir biçimde listele:

`du -ah {{yol/dizin}}`

- Bir dizinin ve alt dizinlerinin boyutlarını, en fazla `n` düzey derinliğe kadar okunabilir biçimde listele:

`du -h -d {{n}} {{yol/dizin}}`

- Mevcut dizinin alt dizinlerindeki tüm `.jpg` dosyalarının boyutlarını okunabilir biçimde listele ve sonunda genel toplamı göster:

`du -ch */*.jpg`
