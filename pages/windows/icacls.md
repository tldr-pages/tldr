# icacls

> Display or modify discretionary access control lists (DACLs) on specified files and directories.
> Replaces the deprecated `cacls` command.
> More information: <https://learn.microsoft.com/windows-server/administration/windows-commands/icacls>.

- Display the DACLs for a file or directory:

`icacls {{path\to\file_or_directory}}`

- Grant permissions (`/grant:r` replaces explicit grants with matching flags; prefix `(OI)(CI)` to inherit on directories):

`icacls {{path\to\file_or_directory}} /grant {{username}}:{{F|M|RX|R|W|D|...}}`

- Deny permissions (`F` blocks all; `M`, `W`, and `D` also deny `SYNCHRONIZE`; prefer specific rights like `(DE)` over `D`):

`icacls {{path\to\file_or_directory}} /deny {{username}}:{{F|M|RX|R|W|D|(DE)|...}}`

- Remove a user's explicit DACL entries (`/remove:g` or `/remove:d` for grants or denies only):

`icacls {{path\to\file_or_directory}} /remove {{username}}`

- Reset ACLs to inherited defaults (`/t` recurses, `/c` continues on errors; append `\*` for contents only):

`icacls {{path\to\directory}} /reset /t /c`

- Enable inheritance (`e`), or disable it and copy (`d`) or remove (`r`) inherited ACEs:

`icacls {{path\to\file_or_directory}} /inheritance:{{e|d|r}}`

- Save DACLs of a directory's recursive contents (excluding the directory itself) to a file:

`icacls {{path\to\directory}}\* /save {{path\to\acl_file}} /t`

- Restore DACLs from a file to a directory's contents (use its parent if saved without `\*`):

`icacls {{path\to\directory}} /restore {{path\to\acl_file}}`
