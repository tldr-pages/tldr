# busctl capture

> Capture D-Bus message traffic and write it as a `libpcap` capture file for analysis with `tcpdump` or Wireshark.
> Requires elevated privileges, because capturing needs to monitor all messages on the bus.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Capture all D-Bus traffic on the bus and write a pcap file to the current directory:

`sudo busctl capture`

- Capture only the traffic of a specific service:

`sudo busctl capture {{service}}`
