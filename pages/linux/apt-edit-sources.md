# apt edit-sources

> Edit the package source files in your preferred text editor, while also providing basic sanity checks.
> The file is locked while editing, and you are asked to edit it again if it fails to parse afterwards.
> More information: <https://manned.org/apt.8>.

- Edit the main package sources file (`/etc/apt/sources.list`):

`sudo apt edit-sources`

- Edit a specific package sources file in `/etc/apt/sources.list.d` (the file name must include its extension, e.g. `.list` or `.sources`):

`sudo apt edit-sources {{filename.ext}}`

- Edit the package sources using a specific text editor:

`sudo apt edit-sources {{[-o|--option]}} Dir::Bin::Editor={{nano}}`
