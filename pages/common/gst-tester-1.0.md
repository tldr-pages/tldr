# gst-tester-1.0

> Launch GStreamer validation test files and print TAP-compatible output.
> Requires `gst-validate-1.0`; tests are skipped if it is not installed.
> More information: <https://gstreamer.freedesktop.org/releases/1.18/#gst-tester-10-new>.

- Run a validation test file and print the results:

`gst-tester-1.0 {{path/to/test.validatetest}}`

- Run a validation test file using fake sinks:

`gst-tester-1.0 {{path/to/test.validatetest}} --use-fakesinks`
