# comm

> Pilih atau abaikan baris yang sama di dua berkas. Kedua berkas harus sudah diurutkan.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/comm-invocation.html>.

- Hasilkan tiga kolom yang dipisahkan tab: baris yang hanya ada di berkas pertama, baris yang hanya ada di berkas kedua, dan baris yang sama:

`comm {{berkas1}} {{berkas2}}`

- Cetak hanya baris yang sama di kedua berkas:

`comm -12 {{berkas1}} {{berkas2}}`

- Cetak hanya baris yang sama di kedua berkas, dengan membaca salah satu berkas dari `stdin`:

`cat {{berkas1}} | comm -12 - {{berkas2}}`

- Dapatkan baris yang hanya ditemukan di berkas pertama, lalu simpan hasilnya ke berkas ketiga:

`comm -23 {{berkas1}} {{berkas2}} >{{hanya_berkas1}}`

- Cetak baris yang hanya ditemukan di berkas kedua, jika kedua berkas belum diurutkan:

`comm -13 <(sort {{berkas1}}) <(sort {{berkas2}})`
