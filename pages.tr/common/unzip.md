# unzip

> Zip arşivlerinden dosya/dizin çıkar.
> Ayrıca bakınız: `zip`.
> Daha fazla bilgi için: <https://manned.org/unzip>.

- Belirli bir arşivdeki tüm dosyaları/dizinleri geçerli dizine çıkar:

`unzip {{yol/arşiv}}.zip`

- Bir arşivdeki dosyaları/dizinleri belirli bir dizine çıkar:

`unzip {{yol/arşiv}}.zip -d {{yol/çıktı}}`

- Bir arşivdeki dosyaları/dizinleri, çıkarılan dosyaların adlarıyla birlikte `stdout`'a çıkar:

`unzip -c {{yol/arşiv}}.zip`

- Windows'ta oluşturulmuş ve adlarında ASCII olmayan karakterler (ör. Çince veya Japonca karakterler) bulunan dosyalar içeren bir arşivi çıkar:

`unzip -O {{gbk}} {{yol/arşiv}}.zip`

- Belirli bir arşivin içeriğini çıkarmadan listele:

`unzip -l {{yol/arşiv}}.zip`

- Bir arşivdeki belirli dosyaları, dizin yollarını yok sayarak geçerli dizine çıkar:

`unzip -j {{yol/arşiv}}.zip {{yol/arşivdeki_dosya1 yol/arşivdeki_dosya2 ...}}`
