# dseditgroup

> Create, edit, delete, and inspect groups in Directory Services on macOS.
> More information: <https://www.unix.com/man-page/osx/1/dseditgroup/>.

- Show the details of a group, including its members:

`dseditgroup -o read {{group_name}}`

- Create a new group:

`sudo dseditgroup -o create {{group_name}}`

- Add a user to a group:

`sudo dseditgroup -o edit -a {{username}} -t user {{group_name}}`

- Remove a user from a group:

`sudo dseditgroup -o edit -d {{username}} -t user {{group_name}}`

- Delete a group:

`sudo dseditgroup -o delete {{group_name}}`

- Check whether a user is a member of a group:

`dseditgroup -o checkmember -m {{username}} {{group_name}}`
