# claude

> An agent-based coding tool that understands your code base and helps you code faster through natural language commands.
> More information: <https://code.claude.com/docs/en/cli-reference>.

- Start an interactive session with an initial prompt:

`claude "{{prompt}}"`

- Print a response non-interactively and exit:

`claude {{[-p|--print]}} "{{prompt}}"`

- Start a session using a specific model:

`claude --model {{sonnet|opus|haiku}}`

- Start a session in a specific permission mode:

`claude --permission-mode {{default|acceptEdits|plan|auto|bypassPermissions}}`

- Allow access to additional directories:

`claude --add-dir {{path/to/directory1 path/to/directory2 ...}}`

- Continue the most recent session:

`claude {{[-c|--continue]}}`

- Interactively select a session to continue:

`claude {{[-r|--resume]}}`

- Update `claude`:

`claude update`
