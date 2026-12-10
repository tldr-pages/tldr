# vestige

> Local Rust safety kernel, signed BLAKE3 audit log, and deterministic memory CLI for AI coding agents.
> More information: <https://github.com/samvallad33/vestige>.

- Display the installed version:

`vestige --version`

- Display help and available subcommands:

`vestige --help`

- Verify the integrity of a local Strata hash-chained audit log directory offline:

`vestige strata-verify {{path/to/data_dir}}`

- Run the MCP server over `stdio`:

`vestige-mcp`

- Inspect safety gate status and active hooks:

`vestige status`
