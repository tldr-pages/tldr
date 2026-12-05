# dseditgroup

> Manipulate macOS DirectoryService group records.
> More information: <https://keith.github.io/xcode-man-pages/dseditgroup.8.html>.

- Display the parameters of a specific group:

`dseditgroup -o read {{group}}`

- Create a new group:

`dseditgroup -o create {{group}}`

- Add a user to a group:

`dseditgroup -o edit -a {{username}} -t user {{group}}`

- Remove a user from a group:

`dseditgroup -o edit -d {{username}} -t user {{group}}`

- Check whether a user is a member of a group:

`dseditgroup -o checkmember -m {{username}} {{group}}`

- Delete a group:

`dseditgroup -o delete {{group}}`
