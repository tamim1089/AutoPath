---
sidebar_position: 1
---

# Week 41 — Detection Engineering

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: small detection lab — Wazuh (or OpenSearch + SIEM) + Sysmon (Windows) + auditd + Falco + Tetragon (Linux)
- For EVERY attack you ran in W36 red team simulation, write detections
- (1) Sigma rule (vendor-agnostic detection format)
- (2) Sysmon or auditd rule (host-level)
- (3) eBPF-based detection via Tetragon (kernel-level)
- Tune to remove false positives on a baseline of normal activity
- Build a mini SOAR pipeline that triages alerts
- ~1500 lines + lab work
- Detection engineering > generic SIEM rules: hypothesis-driven detections tied to ATT&CK techniques with explicit FP/FN budgets
- Sigma: generic detection-rule format compiling to Splunk/Elastic/Sentinel/Sumo queries; the right abstraction
- Sysmon (Sysinternals): Windows EDR you can deploy free; Olaf Hartong's curated config is standard starting point
- eBPF-based detection (Tetragon, Falco): runtime visibility into syscalls, network, file events; the Linux EDR
- ATT&CK mapping: every detection should reference techniques it catches; coverage analytics
- Pyramid of Pain (David Bianco): hashes &lt; IPs &lt; domains &lt; network artifacts &lt; host artifacts &lt; tools &lt; TTPs; detecting TTPs causes maximum attacker pain
- Detection-as-code: rules in git, CI tests against synthetic logs, deploys via pipeline; the modern way
- False-positive budgets: every detection has a tolerable FP rate; above it, analyst tunes out alert; real ops constraint
- File system forensics signals (preview for W42): MFT timeline anomalies, USNJrnl change-journal entries, alternate data streams creation, $LogFile transactional rollback, deleted-file recovery via Sleuth Kit (TSK) — these become signals when you watch the FS in real time
- Sigma (SigmaHQ): generic rule format
- Sysmon + Olaf Hartong's modular config: best practice baseline
- PowerShell-specific detection stack (Wiesner's *PowerShell Automation &amp; Scripting* ch4 — read it back-to-back with W36's red-team chapters because every offensive technique here gets a detection): *Module Logging* (Event ID 4103, logs every cmdlet invocation + bound parameters), *Script Block Logging* (Event ID 4104, logs the deobfuscated script block before execution — defeats most obfuscation), *Protected Event Logging* (encrypts the logs with a public key so even the attacker on-host can't read them back), *PowerShell transcripts* (full input/output capture per session); deploy via GPO. *Downgrade-attack detection* = catch operators forcing PSv2 (which lacks all of the above) — Event ID 400 with EngineVersion=2.0 is the alert; PSv2 should be uninstalled outright on every Server 2016+ host. *EventList* (Microsoft, free) is the tool that generates these GPO + audit-policy templates for you
- Wazuh, OpenSearch, Elastic SIEM, Graylog: open-source SIEM stacks
- Microsoft Sentinel + Microsoft Defender XDR + Log Analytics — the de facto SIEM stack in any Microsoft-shop (which is 60%+ of enterprises in 2026). *KQL* (Kusto Query Language) is the query language across all of them — if you do blue-team in an M365/Azure environment, KQL is the SQL of 2026. Sentinel ingests via data connectors (Defender for Endpoint, Defender for Identity, Entra ID sign-ins, Azure Activity, on-prem via Syslog/CEF + AMA agent), runs analytics rules (KQL queries on schedule + thresholds), creates incidents, automates response via Logic Apps (playbooks). Skim Khan & Olivieri's *Windows Ransomware Detection* chapter 3 for a worked end-to-end Sentinel build
- How EDRs actually see things — the kernel-mode primitives — because if you write detections you need to know what data your sensors CAN and CANNOT collect. All Windows EDRs (Microsoft Defender for Endpoint, CrowdStrike Falcon, SentinelOne, Elastic Endpoint, Sophos InterceptX) are kernel-mode drivers using the same callback primitives covered in W33: PsSetCreateProcessNotifyRoutineEx (process creates), PsSetCreateThreadNotifyRoutine, PsSetLoadImageNotifyRoutine (DLL loads), ObRegisterCallbacks (handle filtering — what stops Mimikatz from opening LSASS), CmRegisterCallbackEx (registry), FltRegisterFilter (minifilter drivers for file ops), WFP for network. ETW (Event Tracing for Windows) consumers in kernel mode see syscall-level events. Knowing this tells you exactly which TTPs you can detect (everything observable through these callbacks) and exactly how advanced malware bypasses you (by being a kernel driver itself that unhooks the callbacks — see W35)
- Falco (CNCF): eBPF-based runtime detection
- Tetragon (Cilium): eBPF-based detection + enforcement; next generation
- OSQuery: SQL queries on endpoints; fleet inventory + light DFIR
- Velociraptor: DFIR + endpoint visibility; excellent
- Suricata, Zeek: network detection (Zeek = behavioral, Suricata = IDS/signature)
- TheHive + Cortex + MISP: case management + automation + threat intel; open-source SOC stack
- Atomic Red Team (Red Canary): atomic tests mapped to ATT&CK — run weekly against your detections
- DetectionLab (Chris Long): pre-built detection lab; fastest way to start
- DeTT&CT: visualize ATT&CK coverage of your detections
