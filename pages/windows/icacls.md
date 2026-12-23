# icacls

> Display or modify discretionary access control lists (DACLs) on specified files and directories.
> Replaces the deprecated `cacls` command.
> More information: <https://learn.microsoft.com/windows-server/administration/windows-commands/icacls>.

- Display the DACLs for a file or directory:

`icacls {{path\to\file_or_directory}}`

- Grant a user specific permissions (use `/grant:r` to replace previously granted explicit permissions with matching inheritance flags; prefix `(OI)(CI)` on directories for inheritance):

`icacls {{path\to\file_or_directory}} /grant {{username}}:{{F|M|RX|R|W|D}}`

- Explicitly deny a user specific permissions (use `F` to block all access; simple rights like `M`, `W`, and `D` also deny `SYNCHRONIZE`, so use specific rights like `(DE)` to avoid blocking read/browse access):

`icacls {{path\to\file_or_directory}} /deny {{username}}:{{F|M|RX|R|W|D}}`

- Remove all explicit occurrences of a user from the DACL (use `/remove:g` or `/remove:d` to target only granted or denied rights):

`icacls {{path\to\file_or_directory}} /remove {{username}}`

- Reset ACLs on a directory and its contents (append `\*` for contents only) to default inherited permissions recursively (`/t`) and continue on errors (`/c`):

`icacls {{path\to\directory}} /reset /t /c`

- Enable inheritance (`e`), disable inheritance and copy inherited ACEs (`d`), or disable inheritance and remove inherited ACEs (`r`):

`icacls {{path\to\file_or_directory}} /inheritance:{{e|d|r}}`

- Save the DACLs of all contents inside a directory and its subdirectories (excluding the directory itself) to an ACL file:

`icacls {{path\to\directory}}\* /save {{path\to\acl_file}} /t`

- Restore stored DACLs from an ACL file to files in a directory (specify the parent directory if saved without `\*`):

`icacls {{path\to\directory}} /restore {{path\to\acl_file}}`
