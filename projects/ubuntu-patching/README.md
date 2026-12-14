# Ubuntu patch prioritization and driver inventory

Out of 126 available updates, I compared two security candidates on an Ubuntu Server VM. The package manager used HTTP sources, while the presence of a DNS utility alone did not establish that a reachable resolver was running. I prioritized the package manager and documented what remained unknown about BIND.

**Stack:** Ubuntu Server, VirtualBox, APT, dpkg, modinfo, lsmod, kernel logs.

```mermaid
flowchart TD
    A[Installed versions] --> C[Compare exposure and changelogs]
    B[Candidate versions] --> C
    C --> D[Update APT]
    C --> E[Check whether BIND serves requests]
    D --> F[Compare installed and candidate versions]
```

## Change record

| Item | Before | Result |
| --- | --- | --- |
| apt | 3.2.0 | 3.2.1ubuntu0.1 installed, matching the candidate |
| bind9-host | DNS utility installed | Resolver exposure remained unverified |
| Automatic updates | Status unknown | Service enabled and running, security source visible in dry run |

The local changelog file was missing after the upgrade. I used the earlier changelog and the installed package version to verify the update. The dry-run capture only shows the start of the run.

## Inspect a comparable VM

These read-only checks use Ubuntu command-line tools. No additional repository code is needed. Results vary by release, package cache and hardware.

```sh
apt list --upgradable
apt-cache policy apt bind9-host
dpkg-query -W apt libapt-pkg7.0
systemctl is-active unattended-upgrades
uname -r
lsmod | tail -n +2 | wc -l
modinfo -F vermagic e1000
```

I counted 78 loaded modules and matched the Intel e1000 driver's kernel version to the running VM. In a separate controlled test, I checked a demonstration module's SHA-256 digest, observed the signature warning in the kernel log and confirmed removal using both the log and the loaded-module list. The digest check and the signature check answered different questions.
