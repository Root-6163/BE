This practical covers **Log Capturing and Event Correlation** using Linux CLI commands, a shell/Python program for log parsing & correlation, and log analysis tools (**XpoLog** / **Kiwi Syslog Server**).

---

### Part 1: Implementation — Set 1 (Linux System Log Capturing)

In Ubuntu/Linux, system logs are stored inside **`/var/log/`**. Run these commands in the terminal to capture and view each log file:

1. **Display Boot Log** (records system startup and service initialization messages):
```bash
sudo cat /var/log/boot.log
# Or using systemd journal:
journalctl -b

```


2. **Display MySQL Log** (records database startup, shutdown, and query/connection errors):
```bash
sudo cat /var/log/mysql/error.log

```


3. **Display Kernel Log** (records hardware, driver, and Linux kernel messages):
```bash
sudo cat /var/log/kern.log
# Or via dmesg:
dmesg | tail -n 20

```


4. **Display Mail Log** (records SMTP/Postfix email delivery, queues, and rejections):
```bash
sudo cat /var/log/mail.log

```


5. **Display Authentication Log** (crucial for security forensics—tracks `sudo`, SSH logins, and failed password attempts):
```bash
sudo cat /var/log/auth.log | grep "Failed password"

```



---

### Part 2: Implementation — Set 2 (Process Log Capturing & `sed` / Shell Script)

Your manual specifies capturing process logs into a `Log` folder on the Desktop, sorting the **top 10 CPU-intensive processes** using `sed` / `ps`, and counting how many times a user-specified process was invoked.

#### **A. Step-by-Step Terminal Commands (Set 2)**

```bash
# 1. Create the Log directory on Desktop and capture running process logs
mkdir -p ~/Desktop/Log
ps -eo pid,ppid,comm,%mem,%cpu --sort=-%cpu > ~/Desktop/Log/ProcessLog

# 2. Extract and display the Top 10 CPU-intensive processes using 'sed'
# (Line 1 is header + lines 2 to 11 are top 10 processes -> total 11 lines)
sed -n '1,11p' ~/Desktop/Log/ProcessLog

# 3. Count how many times a specific process (e.g., 'python3' or 'bash') appears
grep -c "bash" ~/Desktop/Log/ProcessLog

```

#### **B. Complete Shell Script (`log_correlation.sh`) — For Practical Execution & Journal**

Save this script as `log_correlation.sh`, give execute permission (`chmod +x log_correlation.sh`), and run `./log_correlation.sh`:

```bash
#!/bin/bash

LOG_DIR="$HOME/Desktop/Log"
LOG_FILE="$LOG_DIR/ProcessLog"
mkdir -p "$LOG_DIR"

echo "=========================================================="
echo "     LINUX LOG CAPTURING & EVENT CORRELATION SCRIPT"
echo "=========================================================="

# 1. Capture live process snapshot into ProcessLog
ps -eo pid,user,comm,%mem,%cpu --sort=-%cpu > "$LOG_FILE"
echo "[+] Captured current process snapshot into: $LOG_FILE"

# 2. Filter Top 10 CPU-intensive processes using 'sed'
echo -e "\n[1] TOP 10 CPU-INTENSIVE PROCESSES (Filtered via sed):"
echo "----------------------------------------------------------"
sed -n '1,11p' "$LOG_FILE"
echo "----------------------------------------------------------"

# 3. Search & count how many times a user-given process was invoked
echo -e "\n[2] PROCESS INVOCATION FREQUENCY:"
read -p "Enter process name to search (e.g., systemd, bash, python3): " proc_name
count=$(sed -n "/$proc_name/p" "$LOG_FILE" | wc -l)
echo "Process '$proc_name' was invoked $count time(s) in ProcessLog."

# 4. Event Correlation: Correlate failed SSH/Auth login attempts by IP
AUTH_LOG="/var/log/auth.log"
echo -e "\n[3] SECURITY EVENT CORRELATION (Failed Login Attempts):"
if [ -r "$AUTH_LOG" ]; then
    grep "Failed password" "$AUTH_LOG" | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | head -n 5
else
    echo "Run with 'sudo ./log_correlation.sh' to correlate /var/log/auth.log entries."
fi

```

---

### Part 3: Python Program for Log Capturing & Event Correlation (`event_correlator.py`)

If the examiner asks for a **Python program** implementing the four Event Correlation steps (**Filtering $\rightarrow$ Aggregation $\rightarrow$ Masking $\rightarrow$ Root Cause Analysis**), run this self-contained script:

```python
import re
from collections import Counter, defaultdict

# Sample captured system & authentication log entries (simulating /var/log/auth.log & syslog)
CAPTURED_LOGS = [
    "Dec 11 10:01:02 server sshd[1021]: Accepted publickey for admin from 10.0.0.5 port 51220",
    "Dec 11 10:02:10 server sshd[1045]: Failed password for invalid user root from 185.220.101.9 port 44120",
    "Dec 11 10:02:12 server sshd[1046]: Failed password for invalid user admin from 185.220.101.9 port 44122",
    "Dec 11 10:02:14 server sshd[1047]: Failed password for invalid user ubuntu from 185.220.101.9 port 44125",
    "Dec 11 10:02:16 server sshd[1048]: Failed password for invalid user oracle from 185.220.101.9 port 44129",
    "Dec 11 10:02:19 server sshd[1049]: Accepted password for ubuntu from 185.220.101.9 port 44135",
    "Dec 11 10:03:00 server kernel: [1245.11] eth0: Link is Down",
    "Dec 11 10:03:01 server app[2201]: ERROR: Database connection timeout",
    "Dec 11 10:03:02 server web[2205]: ERROR: Upstream gateway unreachable"
]


def correlate_events(logs):
    print("=" * 65)
    print("       LOG CAPTURING & EVENT CORRELATION REPORT")
    print("=" * 65)

    # STEP 1: EVENT FILTERING (Discard normal/benign activity; keep anomalies)
    filtered_events = [
        line for line in logs
        if any(keyword in line for keyword in ["Failed password", "Accepted password", "Link is Down", "ERROR"])
    ]
    print(f"\n[1] EVENT FILTERING: Kept {len(filtered_events)}/{len(logs)} security/error events.")

    # STEP 2: EVENT AGGREGATION (Group duplicate failed logins by Source IP)
    ip_pattern = re.compile(r"from (\d+\.\d+\.\d+\.\d+)")
    failed_attempts = Counter()
    successful_logins = defaultdict(list)

    for event in filtered_events:
        ip_match = ip_pattern.search(event)
        if "Failed password" in event and ip_match:
            failed_attempts[ip_match.group(1)] += 1
        elif "Accepted password" in event and ip_match:
            successful_logins[ip_match.group(1)].append(event)

    print("\n[2] EVENT AGGREGATION (Failed Logins Grouped by IP):")
    for ip, count in failed_attempts.items():
        print(f"    -> IP {ip}: {count} failed login attempts")

    # STEP 3: EVENT MASKING (Suppress downstream app/web errors caused by network link failure)
    network_down = any("Link is Down" in e for e in filtered_events)
    print("\n[3] EVENT MASKING:")
    if network_down:
        print("    -> Primary failure 'eth0: Link is Down' detected.")
        print("    -> Masking downstream 'Database connection timeout' & 'Upstream gateway' alerts.")

    # STEP 4: ROOT CAUSE ANALYSIS (Correlate Brute Force -> Compromise & Hardware Link Failure)
    print("\n[4] ROOT CAUSE ANALYSIS & CORRELATED SECURITY ALERTS:")
    for ip, count in failed_attempts.items():
        if count >= 3 and ip in successful_logins:
            print(f"    [CRITICAL ALERT] Brute-Force Compromise from {ip}!")
            print(f"      Root Cause: {count} rapid failed SSH logins followed by successful login:")
            print(f"      Evidence  : {successful_logins[ip][0]}")
    if network_down:
        print("    [INFRA ALERT] Root cause of service timeouts is physical/virtual NIC 'eth0: Link is Down'.")
    print("=" * 65)


if __name__ == "__main__":
    correlate_events(CAPTURED_LOGS)

```

---

### Part 4: Tool-Based Steps (XpoLog Center Suite & Kiwi Syslog Server)

* **Using XpoLog Center Suite (XPLG):**
1. Launch XpoLog Center (web interface on default port `30303` or cloud trial).
2. Click **Add Data** $\rightarrow$ select **Local/Linux System Logs** (or upload `auth.log` / `ProcessLog`).
3. Select the log pattern/parser (Syslog / Linux messages) and save.
4. Open **Search / Analytics** to filter events by severity (`ERROR`, `WARN`), inspect time-series frequency charts, and correlate anomalies across logs.


* **Using Kiwi Syslog Server (Windows):**
1. Install and launch **Kiwi Syslog Server Console** (listens on **UDP/TCP Port 514**).
2. Configure a Linux host or log generator (`logger -n <Windows_IP> -P 514 "Forensic Test Alert"`) to forward syslog messages to Kiwi Syslog Server.
3. Observe incoming real-time events categorized by **Facility** (e.g., `Auth`, `Kernel`, `Daemon`) and **Severity** (`Emergency`, `Alert`, `Critical`, `Error`, `Warning`, `Info`), and configure rules/filters to trigger email or file alerts on correlated events.



---

### Part 5: Expected External Viva Questions & Answers

#### **1. What is the difference between Log Capturing and Event Correlation?**

* **Log Capturing** is the passive collection and storage of raw event records generated by operating systems, applications, firewalls, and servers (e.g., `/var/log/auth.log`).
* **Event Correlation** is the active intelligence layer that links multiple log entries across different sources and timestamps to detect attack patterns or root causes (e.g., correlating 50 failed SSH logins followed by 1 successful login from the same IP as a brute-force breach).

#### **2. Explain the four stages of Event Correlation.**

1. **Event Filtering:** Discarding benign, routine, or irrelevant log entries so analysts focus only on actionable events.
2. **Event Aggregation (De-duplication):** Merging hundreds of identical repeated alerts (e.g., 500 failed pings from one IP) into a single summary event with a count.
3. **Event Masking:** Suppressing secondary/downstream alerts that are merely side effects of a parent failure (e.g., hiding 20 "app unreachable" alerts when the core router goes down).
4. **Root Cause Analysis (RCA):** Tracing event dependencies across systems to pinpoint the original trigger behind an incident.

#### **3. Where are log files stored in Linux, and name 5 important log files.**

All standard Linux system logs reside in **`/var/log/`**:

1. `/var/log/auth.log` (Ubuntu/Debian) or `/var/log/secure` (RHEL/CentOS): User logins, `sudo` usage, SSH authentication.
2. `/var/log/syslog` or `/var/log/messages`: General system activity and daemon messages.
3. `/var/log/kern.log`: Linux kernel and hardware driver events.
4. `/var/log/boot.log`: System startup and service initialization logs.
5. `/var/log/mail.log` / `/var/log/apache2/access.log`: Mail server and web server request logs.

#### **4. What is Syslog, and what port/protocol does it use?**

* **Syslog** (RFC 5424) is the standard protocol used by network devices, Linux servers, and firewalls to send event messages to a centralized logging server (like Kiwi Syslog Server or Rsyslog).
* Standard Syslog uses **UDP Port 514** (unencrypted), **TCP Port 514** (reliable delivery), and **TCP Port 6514** (encrypted Syslog over TLS).

#### **5. How are Syslog messages classified? (Facility & Severity)**

Every Syslog message carries a **Priority (PRI)** value calculated from two attributes:

* **Facility (0–23):** Identifies *which subsystem* generated the log (e.g., `0` = kernel, `1` = user, `2` = mail, `4` = auth/security).
* **Severity (0–7):** Indicates *how critical* the event is, from **`0` (Emergency — system unusable)** down to **`7` (Debug)**.

#### **6. What is `sed`, and how did you use it in Practical 4?**

* **`sed` (Stream Editor)** is a Unix/Linux command-line utility used to parse, filter, substitute, and transform text streams line-by-line without opening an interactive text editor.
* In Set 2, `sed -n '1,11p' ProcessLog` prints only lines 1 through 11 (header + top 10 CPU-consuming processes), and `sed -n '/process_name/p' ProcessLog` filters matching occurrences of a user-entered process.

#### **7. What is SIEM, and how does it relate to this practical?**

* **SIEM (Security Information and Event Management)**—such as Splunk, IBM QRadar, ELK Stack, or XpoLog—combines **SIM** (long-term log storage for compliance/forensics) and **SEM** (real-time log capturing and event correlation for threat detection).

#### **8. What is Log Rotation (`logrotate`) in Linux?**

* Log files grow continuously and can fill up the disk. Linux uses the **`logrotate`** daemon (configured in `/etc/logrotate.conf`) to automatically archive, compress (`.gz`), rename (`syslog.1`, `syslog.2.gz`), and purge old log files on a daily or weekly schedule.

#### **9. Why is Time Synchronization (NTP) critical for Event Correlation?**

* If a firewall clock is 5 minutes ahead of a web server clock, correlating an attack timeline across both logs becomes inaccurate and can fail legal admissibility in court. **NTP (Network Time Protocol)** ensures all systems share synchronized UTC timestamps.

#### **10. Explain the `ps -eo pid,ppid,comm,%mem,%cpu --sort=-%cpu` command used in Set 2.**

* `ps`: Lists active processes.
* `-e`: Selects **every** process running on the system.
* `-o`: User-defined output columns (`pid` = Process ID, `ppid` = Parent Process ID, `comm` = command name, `%mem` = RAM %, `%cpu` = CPU %).
* `--sort=-%cpu`: Sorts processes in **descending (`-`)** order of CPU usage so the most CPU-intensive processes appear at the top.
