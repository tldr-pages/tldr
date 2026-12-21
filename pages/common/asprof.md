# asprof

> Profile a running Java application with Async-profiler, collecting CPU, allocation, or lock profiles.
> More information: <https://github.com/async-profiler/async-profiler>.

- Start CPU profiling of a Java process by PID:

`asprof start {{pid}}`

- Profile for a fixed duration and write a flame graph to a file:

`asprof -d {{30}} -f {{path/to/flamegraph.html}} {{pid}}`

- Profile a specific event (e.g. allocations) instead of CPU:

`asprof -e {{alloc}} -d {{30}} -f {{path/to/output.html}} {{pid}}`

- Stop profiling and dump the collected data to a file:

`asprof stop -f {{path/to/output.html}} {{pid}}`

- List the profiling events supported by the target JVM:

`asprof list {{pid}}`
