# pytest

> Python testlerini çalıştır.
> Daha fazla bilgi için: <https://docs.pytest.org/en/latest/how-to/usage.html>.

- Belirli dosyalardaki testleri çalıştır:

`pytest {{yol/test_dosyası1.py yol/test_dosyası2.py ...}}`

- Adı belirli bir anahtar kelime ifadesiyle eşleşen testleri çalıştır ([k]eyword):

`pytest -k {{ifade}}`

- Bir test başarısız olur olmaz ya da hatayla karşılaşınca çık:

`pytest {{[-x|--exitfirst]}}`

- İşaretçilerle eşleşen ya da onları hariç tutan testleri çalıştır:

`pytest -m {{işaretçi_adı1 and not işaretçi_adı2}}`

- Son başarısız testten devam ederek bir test başarısız olana kadar çalıştır:

`pytest {{[--sw|--stepwise]}}`

- Testleri çıktıyı yakalamadan çalıştır:

`pytest {{[-s|--capture=no]}}`

- Testleri artırılmış ayrıntı düzeyiyle çalıştır ve her testin adını göster:

`pytest {{[-v|--verbose]}}`
