# wait4x redis

> Wait for a Redis server to become ready, or for a key to reach an expected state.
> More information: <https://github.com/wait4x/wait4x#redis>.

- Wait for a Redis server to become available:

`wait4x redis {{redis://localhost:6379}}`

- Wait for a Redis server using a username, password, and database number:

`wait4x redis {{redis://user:password@localhost:6379/1}}`

- Wait for a Redis server over a Unix socket:

`wait4x redis {{unix://user:password@/path/to/redis.sock?db=1}}`

- Wait for a key to exist:

`wait4x redis {{redis://localhost:6379}} --expect-key {{FOO}}`

- Wait for a key's value to match a `regex`:

`wait4x redis {{redis://localhost:6379}} --expect-key "{{FOO=^ready$}}"`
