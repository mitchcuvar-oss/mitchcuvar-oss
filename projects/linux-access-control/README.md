# Linux file access | Two different permission failures

A shared ledger blocked a teammate's edits while a confidential report was readable outside the group. I fixed the two paths separately in an Ubuntu Server VM using fictitious Finance data.

**Stack:** Linux discretionary access control, POSIX ACLs, setgid, chmod, chgrp, namei, getfacl and umask.

```mermaid
flowchart TD
    A[Account and group membership] --> B[Directory traversal]
    B --> C[File mode and ACL mask]
    C --> D[Read or edit test]
    D --> E[Record allowed and denied actions]
```

| Path | Cause | Change and check |
| --- | --- | --- |
| Shared ledger | Group ownership was inherited, but a file was 644 | Kept the directory at 2770, changed the shared file to 660 and verified the teammate could edit |
| Confidential report | Directory 755 and file 644 allowed outside reads | Set the group to finance and modes to 750 and 640. Two analysts retained read access and the outside account was denied |
| Auditor exception | Directory read allowed listing but lacked traversal | Identified execute-only directory access plus file read as the intended correction |

## Review or reproduce

Open the [access matrices](access-matrices.pdf) and [report with screenshots](access-control-report.pdf). The matrices cover five account contexts and distinguish expected outcomes from observed checks. The auditor correction and revocation lack final screenshot evidence.

On a comparable Ubuntu test VM with the `acl` package and the same fictitious accounts, inspect each path component and test actual access as separate users. These commands assume administrator access to the VM.

```sh
report=/srv/finance/reports/salaries.csrv
namei -l "$report"
getfacl /srv/finance/reports "$report"
sudo -u alice test -r "$report" && echo "Analyst can read"
sudo -u carol test -r "$report" && echo "Unexpected access"
```

Check that the file exists and both users resolve first. A missing path or failed account lookup can also make a read test fail. The original report discloses AI assistance. Its concluding reference to mandatory access control should read discretionary access control.
