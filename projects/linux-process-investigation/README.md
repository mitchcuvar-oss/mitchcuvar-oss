# Linux Process Investigation and Resource Controls

Investigated a suspicious background process in an Ubuntu Server VM for an operating-system security course. This project demonstrates host investigation, evidence interpretation, service containment, and resource-control verification.

## Work performed
- Used top, htop, pmap, and /proc to examine CPU usage, memory mappings, and process permissions.
- Traced file activity with strace and identified writes to a hidden .cache/.sysprofile file.
- Connected a respawning script to cupsd-helper.service, then stopped and disabled the service; verified inactive and disabled states.
- Completed a bounded 512 MiB, 30-second stress-ng test after troubleshooting an unsupported method and SIGILL failure.
- Configured a separate test service with MemoryMax=200M and verified the effective limit of 209715200 bytes before cleanup.

## Evidence and scope
[Original report with screenshots](process-investigation-report.pdf)

Academic lab, not a production incident or confirmed malware analysis. The trace establishes observed file activity, not data exfiltration. The memory cap was verified on a separate test service. Missing OOM checks and uncaptured process details are identified in the report; they are not claimed as verified findings. The report discloses AI-assisted command troubleshooting.
