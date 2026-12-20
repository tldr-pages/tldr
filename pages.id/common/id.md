# id

> Tampilkan identitas pengguna dan grup saat ini.
> Lihat juga: `logname`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/id-invocation.html>.

- Tampilkan ID pengguna (UID) dan ID grup (GID) milik pengguna saat ini, beserta grup yang diikutinya:

`id`

- Tampilkan identitas pengguna saat ini:

`id {{[-un|--user --name]}}`

- Tampilkan identitas pengguna saat ini dalam bentuk angka:

`id {{[-u|--user]}}`

- Tampilkan identitas grup utama saat ini:

`id {{[-gn|--group --name]}}`

- Tampilkan identitas grup utama saat ini dalam bentuk angka:

`id {{[-g|--group]}}`

- Tampilkan semua grup yang diikuti pengguna saat ini:

`id {{[-Gn|--groups --name]}}`

- Tampilkan ID pengguna (UID) dan ID grup (GID) milik pengguna tertentu, beserta grup yang diikutinya:

`id {{nama_pengguna}}`

- Tampilkan informasi pengguna berdasarkan nomor UID secara eksplisit, bukan nama/username:

`id +{{nomor_uid}}`
