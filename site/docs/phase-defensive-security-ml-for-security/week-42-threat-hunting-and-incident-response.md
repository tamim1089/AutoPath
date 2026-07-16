---
sidebar_position: 2
---

# Week 42 — Threat Hunting and Incident Response

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: simulate an incident in your lab
- Pre-stage a 'breach' with realistic artifacts: Mimikatz dropped, scheduled task persistence, data exfiltrated via DNS tunneling
- Do a full IR end-to-end
- (1) Detection — should catch via W41 sigs
- (2) Triage and scoping
- (3) Containment (isolate first, eradicate later)
- (4) Memory acquisition + analysis with Volatility 3
- (5) Disk forensics with Velociraptor / Eric Zimmerman's tools
- (6) Timeline construction with plaso/log2timeline
- (7) IOC extraction and threat intel correlation
- (8) Full postmortem with kill-chain reconstruction
- ~40 hours
- Triage minutes matter; SANS PICERL model (Preparation, Identification, Containment, Eradication, Recovery, Lessons) is the standard frame
- Containment is NOT eradication; isolate first, eradicate later; premature eradication burns intel
- Memory forensics: Volatility 3 + procdump; LSASS dumps, malicious processes, injected code, network connections at time of capture
- Memory-forensics deep with Volatility — Ligh/Case/Levy/Walters's *The Art of Memory Forensics* is the 900-page reference and the only book that connects each Volatility plugin to the kernel data structure it parses. Windows plugin chain (real triage order): *imageinfo* / *kdbgscan* to identify profile → *pslist*/*psscan*/*pstree* (psscan uses pool-tag scanning to find unlinked-from-PsActiveProcessHead processes that *pslist* misses — the standard hidden-process technique) → *cmdline* for full process arguments → *handles* + *privs* to see token contents and elevated privileges (SeDebugPrivilege, SeBackupPrivilege are RED FLAGS on a non-admin process) → *netscan* for connections + listeners, *connections*/*sockets* for older OSes; hidden connections re-found via raw socket structures even if hooked from API view → *malfind* for RWX private memory regions (the classic code-injection signal) + *ldrmodules* to compare three module lists Windows maintains and find unlinked DLLs → *vad* + *vadinfo* + *vaddump* for the Virtual Address Descriptor tree → *hollowfind* (community plugin) for process hollowing → *impscan* to rebuild import tables of injected PE files → *dlllist* + *dlldump* to extract loaded modules → *svcscan* for service-based persistence (parses _SERVICE_RECORD; finds services whose registry key was deleted to hide)
- Volatility for Windows registry forensics (registry hives live in kernel memory as *CMHIVE* structures, parseable by Volatility without disk access): *hivelist* + *printkey* for raw keys, *userassist* (GUI-program execution history per user), *shimcache* + *amcache* (program-execution evidence — the AppCompatCache and Amcache.hve persist execution metadata across reboots and survive most cleanup attempts), *shellbags* (folders the user has opened in Explorer — reconstructs user activity even on remote shares), *hashdump* + *lsadump* + *cachedump* (SAM hashes + LSA secrets + cached domain credentials → cracking material AND incident scoping)
- Volatility for Windows kernel forensics + rootkits (the chapter that justifies the book): *modules* + *modscan* + *driverscan* to find loaded kernel drivers (drivers unlinked from PsLoadedModuleList still found via pool scanning); *ssdt* + *driverirp* audit the System Service Descriptor Table and IRP major-function tables for hooked entries (legitimate hooks come from a small set of vendors — anything else is suspect); *callbacks* dumps the Ps/Cm/Ob notification callbacks (the W33+W35+W41 primitives) — both EDRs and rootkits register here, so this plugin alone tells you what's watching the system AND what's hiding in plain sight; *timers* finds kernel timers used for stealth scheduling; *devicetree* for the I/O stack (drivers can sit at any layer)
- Volatility Windows GUI subsystem analysis (*Art of Memory Forensics* chapters 14-15 — a unique skill, almost nobody else teaches it): *sessions*, *wndscan*, *windows*, *messagehooks*, *eventhooks*, *atoms* + *atomscan*, *clipboard*; useful for catching keyloggers (WH_KEYBOARD_LL global window hooks are visible here), bankers (in-process API hooking via window-message redirection), clipboard-stealers that wait for crypto-wallet addresses
- Volatility on Linux is its own art (Part III of the book): unlike Windows, Linux memory forensics needs a per-kernel *profile* built from System.map + kernel debug symbols — generate with *dwarf2json* (Vol3) or *vol.py -f --info* for Vol2; once profiled, the parallel plugins are *linux_pslist* / *linux_psaux* / *linux_pstree*, *linux_netstat*, *linux_lsmod* + *linux_check_modules* to detect hidden modules, *linux_check_syscall* / *linux_check_idt* for system-call-table hooks, *linux_keyboard_notifiers* for kernel-mode keyloggers, *linux_check_tty* for TTY-handler hooks. Userland rootkit detection: *linux_proc_maps* + *linux_library_list* finds *LD_PRELOAD* hijacks; *linux_plthook* finds *GOT/PLT overwrites*; inline hooks need byte-pattern comparison against a clean copy of the library — the same primitives Baines's anti-reversing book teaches from the malware author's side (W31/W35)
- Windows artifacts: Event Logs (Security, Sysmon, PowerShell), Prefetch, ShimCache, Amcache, MFT, USNJrnl, Registry, ScheduledTasks, WMI subscriptions
- Linux artifacts: auth.log, journalctl, ~/.bash_history, /var/log/, /etc/cron*, ~/.ssh/authorized_keys, ptrace logs
- Cloud forensics: CloudTrail, S3 access logs, VPC flow logs, GuardDuty findings — different forensics, same discipline; for Azure: Entra ID sign-in logs, Unified Audit Log (M365), Azure Activity Log, Defender for Cloud alerts — Burrough's *Pentesting Azure Applications* from W36 doubles as a what-to-look-for guide on the defender side
- Mobile forensics is its own discipline you'll meet in real engagements (covered in Chuck Easttom's *An In-Depth Guide to Mobile Device Forensics*): iOS workflow — physical extraction via Cellebrite UFED Premium / GrayKey on supported devices, logical/iCloud-backup extraction with iMazing / Magnet AXIOM / Oxygen Forensics / MobilEdit / Reincubate, file-system extraction post-jailbreak (checkra1n on A11 and earlier). Android workflow — ADB logical pull from /data/data and /sdcard, MTK / Qualcomm *EDL* mode for low-level physical via vendor protocols, Cellebrite UFED + Magnet AXIOM, F2FS/JFFS2/YAFFS file-system specifics for flash storage, full-disk encryption considerations on modern devices. JTAG / chip-off for adversarial physical extraction when the device is locked or damaged. Commercial tools dominate: Cellebrite UFED ~$15K/year, Magnet AXIOM ~$5K/year — know they exist, know their per-device licensing model if you do consulting
- Ransomware-specific IR workflow (Khan/Olivieri *Windows Ransomware Detection* ch8 is the worked example): *Phase 1* validate the alert (false-positive rate on "ransomware detected" is non-trivial — backup software, legitimate encryption tools fire it). *Phase 2* impact discovery — what's encrypted on disk AND what was exfiltrated (modern ransomware is double-extortion since Maze 2019 — DLS data-leak sites are where you confirm). *Phase 3* attack-vector ID — initial access via phishing / RDP / VPN-bug / external-app-vuln / supply-chain; pivot via timeline (W42 plaso) to first malicious activity. *Phase 4* contain (isolate by network ACL, don't power off — kills volatile memory + may trigger anti-forensics watchdogs). *Phase 5* negotiate / pay / restore decision (legal + insurance + executive call, not yours), check NoMoreRansom.org for available decryptors for the family. *Phase 6* rebuild + harden — the attack-vector + every persistence mechanism must be eliminated before bringing systems back; otherwise re-ransom in 6 weeks (this is common)
- On-disk filesystem forensics by FS (essential because recovery primitives differ per FS): FAT/exFAT (cluster chains + directory-entry resurrection), NTFS (MFT records, $LogFile transactional replay, $UsnJrnl change journal, alternate data streams, $Recycle.Bin, $I30 INDX records), EXT3/4 (inode tables, journal replay, extent trees, htree indexing), XFS (B+ tree traversal, allocation-group free-space, deleted inode recovery), Btrfs (CoW B-tree analysis, subvolume snapshots) — same disk, very different recovery strategies; W10 introduced these layouts, here you USE them
- Volatility 3: memory forensics
- Velociraptor: endpoint DFIR
- Eric Zimmerman's tools (KAPE, MFTECmd, AmcacheParser, ShimCacheParser): Windows forensics suite
- Sleuth Kit + Autopsy: disk forensics — fls, icat, blkstat, fsstat, istat are the command-line workhorses
- plaso / log2timeline: super-timeline construction
- Chainsaw, Hayabusa: Windows event log analysis
- MISP: threat intel sharing platform
- VirusTotal + URLScan + AlienVault OTX + Censys + Shodan: investigative resources
