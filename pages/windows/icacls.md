# icacls

> Display or modify discretionary access control lists (DACLs) on specified files and directories.
> Replaces the deprecated `cacls` command.
> More information: <https://learn.microsoft.com/windows-server/administration/windows-commands/icacls>.

- Display the DACLs for a file or directory:

`icacls {{path\to\file_or_directory}}`

- Grant a user specific permissions (use `/grant:r` to replace previously granted explicit permissions):

`icacls {{path\to\file_or_directory}} /grant {{username}}:{{N|F|M|RX|R|W|D}}`

- Explicitly deny a user specific permissions:

`icacls {{path\to\file_or_directory}} /deny {{username}}:{{N|F|M|RX|R|W|D}}`

- Remove all occurrences of a user from the ACL (use `/remove:g` or `/remove:d` to target only granted or denied rights):

`icacls {{path\to\file_or_directory}} /remove {{username}}`

- Reset ACLs to default inherited permissions recursively (`/t`) and continue on errors (`/c`):

`icacls {{path\to\directory}} /reset /t /c`

- Enable inheritance (`e`), disable inheritance and copy ACEs (`d`), or disable inheritance and remove inherited ACEs (`r`):

`icacls {{path\to\file_or_directory}} /inheritance:{{e|d|r}}`

- Save the DACLs of all files in a directory and its subdirectories to an ACL file:

`icacls {{path\to\directory}}\* /save {{path\to\acl_file}} /t`

- Restore stored DACLs from an ACL file to files in a directory:

`icacls {{path\to\directory}} /restore {{path\to\acl_file}}`
