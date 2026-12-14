# AWS honeypot | When the reporting dashboard showed zero

I deployed a short-lived Ubuntu EC2 instance with SANS DShield. The first obstacle was an SSH timeout. The security group allowed an IPv6 source while my Windows client used IPv4. I replaced the mismatched rule with one scoped to my address, confirmed the host identity and reconnected after installation.

**Question:** Was the sensor receiving traffic while ISC My Reports showed zero firewall records?

```mermaid
flowchart TD
    A[Inbound TCP traffic] --> B[EC2 security group]
    B --> C[Ubuntu host firewall]
    C --> D[Local DShield log]
    D --> E[Ten observed SYN packets]
    D -. Reporting delay possible .-> F[ISC My Reports]
```

## What reached the host

The [sanitized sample](sample.csv) preserves the order, relative seconds, destination ports and TCP flags from the terminal capture on December 3, 2026. Each distinct source address has a different letter. I excluded host identifiers, raw IP addresses and account details.

- **10 SYN packets, 10 distinct destination ports, 10 distinct source addresses, 41 seconds from first to last.** The sample includes 502, 80 and 18080. No single port dominated.
- The mix is consistent with broad automated probing. A SYN alone cannot establish a completed handshake, application identity or compromise. A longer capture would help distinguish repeated probes from isolated attempts.
- Cowrie had no entries at that check. The [ISC worldwide summary](https://isc.sans.edu/top10.html/date.html?date=2026-12-03) covers other sensors too. I kept those figures out of the local counts and verified EC2 termination after collecting the sample.

## Reproduce the counts offline

From this directory, run `python3 summarize.py` with Python 3.9 or newer. No AWS account, network access or additional packages are required. The script reads the included CSV. It reports the elapsed time between observations, not the lifetime of the server.

**Stack:** AWS EC2, Ubuntu Server, Windows OpenSSH, DShield, Linux firewall logs. The Python summary is a companion to the original log review.
