# Why a stopped process kept coming back

In an Ubuntu Server VM, terminating a background script changed its process ID from 35695 to 35790. The service manager was restarting it. I confirmed the restart in the unit status, disabled the unit, then stopped the running instance and checked both states separately.

**Stack:** Ubuntu Server, systemd, top, htop, pmap, strace, vmstat and stress-ng.

```mermaid
flowchart TD
    A[CPU outlier] --> B[Inspect process and file writes]
    B --> C[New PID after termination]
    C --> D[Check systemd restart counter]
    D --> E[Disable startup and stop unit]
    E --> F[Verify inactive and disabled]
```

## Review the evidence

Open the [investigation report](process-investigation-report.pdf) with any PDF reader. No installation is needed.

- Figures 1–6 show the CPU samples, memory mappings and a 44-byte write to a hidden profile file. The trace provides evidence of a local write. It cannot establish data exfiltration.
- Figures 11–14 show the replacement PID, scheduled restart and final service states. Disabling startup left the running instance active.
- Figure 15 documents a **separate** resource-control test. I verified that a 200 MiB limit appeared as 209,715,200 bytes. I did not verify an out-of-memory kill.

## Repeat the state checks

On an Ubuntu VM with systemd, substitute a test unit you control. These queries only read state. A missing unit cannot verify the earlier result.

```sh
unit=lab-test.service
systemctl show "$unit" -p ActiveState -p UnitFileState -p MemoryMax -p NRestarts
```

In a bounded memory test, the default stressor failed with SIGILL and the suggested alternative was unavailable. I checked the installed methods, selected `write64` and completed the 512 MiB test in 30.07 seconds. The cause of the original signal remains open.

The original VM exercise includes a disclosure of AI-assisted troubleshooting.
