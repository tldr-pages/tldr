# peazip

> File archiver and archive manager.
> More information: <https://peazip.github.io/peazip-command-line.html>.

- Open the archive creation interface and configure archive options:

`peazip -add2archive {{path/to/file_or_directory}}`

- Create a new ZIP archive from multiple files and directories:

`peazip -add2zip {{path/to/file1 path/to/file2 ...}}`

- Securely delete selected files:

`peazip -add2wipe {{path/to/file1 path/to/file2 ...}}`

- Extract an archive into its containing directory:

`peazip -ext2here {{path/to/archive}}`

- Extract an archive using the smart new-folder policy:

`peazip -ext2folder {{path/to/archive}}`

- List the contents of an archive:

`peazip -ext2list {{path/to/archive}}`
