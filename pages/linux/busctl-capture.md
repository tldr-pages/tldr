# busctl capture

> Capture D-Bus messages in `pcap` format for inspection in Wireshark.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Capture all system bus traffic to a `pcap` file:

`busctl capture > {{path/to/capture.pcap}}`

- Capture traffic for one or more specific services:

`busctl capture {{service1 service2 ...}} > {{path/to/capture.pcap}}`

- Capture traffic on the user bus:

`busctl capture --user > {{path/to/capture.pcap}}`

- Capture traffic filtered by a D-Bus match expression:

`busctl capture --match {{type='signal'}} > {{path/to/capture.pcap}}`
