# shuffledns

> Fast subdomain enumeration tool that wraps `massdns` for active bruteforcing and resolving.
> Note: Requires `massdns` and a list of valid DNS resolvers, available at <https://public-dns.info/nameservers.txt>.
> More information: <https://github.com/projectdiscovery/shuffledns>.

- Bruteforce subdomains of a domain using a wordlist and resolvers:

`shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} -mode bruteforce`

- Resolve a list of subdomains:

`shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} {{[-l|-list]}} {{path/to/subdomains.txt}} -mode resolve`

- Use a specific `massdns` binary:

`shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} {{[-m|-massdns]}} {{path/to/massdns}} -mode bruteforce`

- Write results to a file:

`shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} {{[-o|-output]}} {{path/to/output.txt}} -mode bruteforce`

- Read subdomains from `stdin` and resolve them:

`cat {{path/to/subdomains.txt}} | shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} -mode resolve`

- Output results in newline-delimited JSON format:

`shuffledns {{[-d|-domain]}} {{example.com}} {{[-r|-resolver]}} {{path/to/resolvers.txt}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} {{[-j|-json]}} -mode bruteforce`
