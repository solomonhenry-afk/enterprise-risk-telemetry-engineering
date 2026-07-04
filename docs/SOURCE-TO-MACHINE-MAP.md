# Source-to-Machine Map

| Source ID | Source | Machine / Platform | Current Access Method | Task 1 Use |
|---|---|---|---|---|
| SRC-001 | Suricata | pfSense | SSH to pfSense, Task 9 pipeline artifacts, Splunk | Detection telemetry |
| SRC-002 | pfSense firewall logs | pfSense | pfSense web GUI, SSH, Splunk | Firewall and segmentation telemetry |
| SRC-003 | Splunk SIEM | Splunk server | Splunk web interface and saved searches | Cross-source exports and metrics |
| SRC-004 | Active Directory | `WIN-IFT0OS1BH7T` | PowerShell as `lab\administrator` | Identity and privileged-access validation |
| SRC-005 | Windows Security logs | Domain Controller / Windows client | Splunk searches and Event Viewer | Identity and audit telemetry |
| SRC-006 | Sysmon | Windows endpoint(s) | Splunk searches | Endpoint detection telemetry |
| SRC-007 | Linux auth logs | Kali Linux | Local terminal access | SSH and sudo telemetry |
| SRC-008 | PowerShell logs | Domain Controller / Windows client | Splunk and Event Viewer | Privileged execution telemetry |
| SRC-010 | East-west traffic evidence | Splunk / packet-analysis artifacts | Existing Task 6 evidence | Lateral-movement governance |
| SRC-012 | BloodHound | Kali Linux + AD | BloodHound collection workflow | Future IAM attack-path enrichment |
