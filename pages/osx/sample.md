# sample

> Profile a process during a time interval.
> More information: <https://keith.github.io/xcode-man-pages/sample.1.html>.

- Sample a process by its name for 10 seconds:

`sample {{process_name}}`

- Sample a process by its process ID for 10 seconds:

`sample {{process_id}}`

- Sample a process for 5 seconds with a 10-millisecond interval between samples:

`sample {{process_id}} 5 10`

- Wait for a process to appear, then sample it for 10 seconds:

`sample {{process_name}} -wait`

- Write the sampling report to a specific file:

`sample {{process_id}} -file {{path/to/output.txt}}`

- Include full paths to source files in the report:

`sample {{process_id}} -fullPaths`
