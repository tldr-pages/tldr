# git stash

> Simpan sementara perubahan Git lokal di area penampungan sementara.
> Informasi lebih lanjut: <https://git-scm.com/docs/git-stash>.

- Simpan sementara perubahan saat ini yang belum di-commit:

`git stash`

- Simpan sementara perubahan saat ini, termasuk berkas baru yang belum dilacak:

`git stash {{[-u|--include-untracked]}}`

- Pilih secara interaktif bagian dari berkas yang berubah untuk disimpan sementara:

`git stash {{[-p|--patch]}}`

- Tampilkan daftar semua stash:

`git stash list`

- Tampilkan perubahan dalam bentuk patch antara stash dan commit saat entri stash tersebut pertama kali dibuat:

`git stash show {{[-p|--patch]}}`

- Terapkan stash dan hapus dari daftar stash jika penerapannya tidak menimbulkan konflik:

`git stash pop`

- Hapus stash terbaru:

`git stash drop`

- Hapus semua stash:

`git stash clear`
