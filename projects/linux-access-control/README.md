# Linux Access Control and Least Privilege

Configured and tested a Finance file-sharing environment in an Ubuntu Server VM. This project demonstrates Linux access management, exposure remediation, permission troubleshooting, and access-matrix documentation.

## Work performed
- Used separate accounts and finance-group membership to separate analyst access from other staff.
- Configured a setgid shared directory at mode 2770 and corrected shared files to mode 660 for analyst collaboration.
- Remediated a world-readable confidential report using group ownership, directory mode 750, and file mode 640.
- Tested allowed and denied actions as individual users, including an administrative account without sudo.
- Used setfacl/getfacl and namei to analyze ACL masks, directory traversal, and file access; compared umask defaults.

## Evidence
- [Original report with screenshots](access-control-report.pdf)
- [Access matrices](access-matrices.pdf)

## Validation boundary
Analyst collaboration and blocking the unauthorized staff account are captured. The auditor ACL shown in screenshots grants directory read without execute, allowing listing but preventing the required file read. The report identifies directory --x as the correction and reports subsequent success without screenshots. Corrected/revoked auditor access in the matrices is therefore not independently screenshot-verified. This distinction demonstrates why permissions require user-level validation.

Academic lab with fictitious Finance data. The original report includes AI-assistance disclosure. Its final reference to mandatory access control should read discretionary access control (DAC); this lab evaluates Unix permissions and POSIX ACLs, not an SELinux/AppArmor policy.
