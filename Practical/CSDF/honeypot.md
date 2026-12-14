This practical covers the **Design, Setup, and Analysis of a Honeypot** using **KFSensor** on Windows 10 (Set 1) and a **Python/Custom Honeypot Prototype** (Set 2—useful both for your `.rar` code setup and for demonstrating a live prototype during your practical/oral exam).

---

### Part 1: Implementation — Set 1 (Setting Up a Honeypot on Windows 10 using KFSensor)

**KFSensor** is a Windows-based **Low-Interaction Intrusion Detection System (IDS) Honeypot** that simulates vulnerable network services (HTTP, FTP, Telnet, SMTP, SSH, RDP, SMB) and logs every connection, port scan, and exploit payload.

#### **Step-by-Step Execution (Set 1)**

1. **Prerequisite (Packet Capture Driver):**
* Install **WinPcap** or **Npcap** (with WinPcap API-compatible mode checked) so KFSensor can monitor raw network packets on your Windows network interface.


2. **Install & Launch KFSensor:**
* Download and install **KFSensor** (KeyFocus Sensor) on Windows 10.
* Run **KFSensor** as **Administrator**.
* During initial setup, choose the default simulated server profile (emulates Windows/IIS/FTP/Telnet services) and verify the top status bar turns **Green (Active / Monitoring)**.


3. **Simulate an Attack (From Another Machine or Localhost):**
* Open Command Prompt / Kali Linux / Nmap and probe the Windows machine's IP address (e.g., `192.168.1.10`):



```bash
# 1. Port Scan against the Honeypot
nmap -sV 192.168.1.10

# 2. Simulate an unauthorized Telnet / FTP / HTTP login attempt
telnet 192.168.1.10 21
curl http://192.168.1.10/admin

```

4. **Observe Alerts & Forensic Logs in KFSensor:**
* KFSensor immediately plays an alert sound, changes the triggered service icon (e.g., `Port 21 FTP`, `Port 23 Telnet`, `Port 80 IIS HTTP`) from green to **Red (High Severity)** or **Amber (Medium Severity)**, and records:
* **Visitor IP Address & Source Port** (Attacker's IP)
* **Targeted Port & Emulated Service** (e.g., `21/TCP - FTP`)
* **Timestamp & Duration**
* **Captured Attack Payload / Commands** (e.g., `USER admin`, `PASS 123456`, `GET /admin HTTP/1.1`)


* **Export Logs:** Go to **File $\rightarrow$ Export** (or save `.kfs` / `.csv` event logs) for forensic reporting.



---

### Part 2: Implementation — Set 2 (Python Low-Interaction Honeypot Prototype)

Many lab manuals include a lightweight Python socket honeypot inside `csdf practical 5 set 2 HoneyPot.rar` that opens decoy ports (such as FTP `2121`, Telnet `2323`, or HTTP `8080`), sends a fake service banner to lure the attacker, and logs every keystroke/command and IP address to `honeypot_log.txt`.

#### **Complete Honeypot Prototype Code (`honeypot.py`)**

```python
import socket
import threading
import datetime

# Decoy ports and fake banners to lure attackers
DECOY_SERVICES = {
    2121: b"220 (vsFTPd 2.3.4 - Vulnerable FTP Service Ready)\r\nUSER: ",
    2323: b"Ubuntu 20.04.6 LTS Telnet Server\r\nlogin: ",
    8080: b"HTTP/1.1 200 OK\r\nServer: Apache/2.2.8 (Ubuntu)\r\n\r\n<h1>Admin Login Portal</h1>\r\n"
}

LOG_FILE = "honeypot_events.log"


def log_intrusion(port, client_ip, client_port, payload):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] ALERT | Target Port: {port} | "
        f"Attacker IP: {client_ip}:{client_port} | Payload: {payload!r}\n"
    )
    print(entry.strip())
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)


def handle_attacker(client_socket, client_addr, port, banner):
    client_ip, client_port = client_addr
    log_intrusion(port, client_ip, client_port, "CONNECTION_OPENED")

    try:
        # Send decoy service banner to trick attacker/scanner
        client_socket.sendall(banner)
        client_socket.settimeout(15.0)

        # Capture attacker's commands or credentials
        data = client_socket.recv(1024)
        if data:
            decoded_payload = data.decode("utf-8", errors="replace").strip()
            log_intrusion(port, client_ip, client_port, decoded_payload)
            client_socket.sendall(b"Access Denied. Incident Logged.\r\n")
    except Exception as e:
        log_intrusion(port, client_ip, client_port, f"SESSION_CLOSED ({e})")
    finally:
        client_socket.close()


def start_honeypot_listener(port, banner):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print(f"[+] Decoy Honeypot Service active on Port {port}...")

    while True:
        client_sock, addr = server.accept()
        thread = threading.Thread(
            target=handle_attacker, args=(client_sock, addr, port, banner), daemon=True
        )
        thread.start()


if __name__ == "__main__":
    print("=" * 60)
    print("       LOW-INTERACTION HONEYPOT PROTOTYPE ACTIVE")
    print("=" * 60)
    for port, banner in DECOY_SERVICES.items():
        t = threading.Thread(target=start_honeypot_listener, args=(port, banner), daemon=True)
        t.start()

    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\n[!] Shutting down Honeypot.")

```

#### **How to Run & Test Set 2**

1. Start the honeypot in Terminal 1:
```bash
python honeypot.py

```


2. Simulate an attacker in Terminal 2:
```bash
nc 127.0.0.1 2323
# Type fake credentials like: admin

```


3. **Sample Output (`honeypot_events.log` & Console):**
```text
[+] Decoy Honeypot Service active on Port 2121...
[+] Decoy Honeypot Service active on Port 2323...
[+] Decoy Honeypot Service active on Port 8080...
[2026-12-11 15:05:10] ALERT | Target Port: 2323 | Attacker IP: 127.0.0.1:54312 | Payload: 'CONNECTION_OPENED'
[2026-12-11 15:05:14] ALERT | Target Port: 2323 | Attacker IP: 127.0.0.1:54312 | Payload: 'admin'

```



---

### Part 3: On-Paper "Ditto" Task Preparation (If Asked to Draw/Write on Paper)

If the external examiner asks you to design/draw the **Honeypot Architecture** on paper:

```text
                       [ Internet / Attacker ]
                                  |
                         (Probes / Exploits)
                                  v
                    +---------------------------+
                    |   Firewall / Honeywall    |  <-- Strict Isolation & Outbound Control
                    +---------------------------+
                       /                     \
       (Legitimate Traffic)            (Suspicious / Decoy Traffic)
                     /                         \
                    v                           v
        +-----------------------+   +-----------------------+
        | Production Servers    |   |   HONEYPOT SYSTEM     |
        | (Real Web / DB Apps)  |   | (KFSensor / Cowrie)   |
        +-----------------------+   +-----------------------+
                                                |
                                    (Captures IP, Payloads,
                                     Tools & Timestamps)
                                                v
                                    +-----------------------+
                                    | Logging & Alerting    |
                                    | (SIEM / Forensic Log) |
                                    +-----------------------+

```

---

### Part 4: Expected External Viva Questions & Answers

#### **1. What is a Honeypot, and why is it said that "a honeypot is not a security prevention mechanism"?**

* A **honeypot** is a decoy computer system or simulated network service intentionally placed on a network to lure attackers, detect unauthorized access, and capture their tactics, tools, and payloads.
* It is **not a preventive control** (unlike a firewall or antivirus that blocks attacks) because it does not directly stop attackers from entering the network; instead, it is a **detective and intelligence-gathering tool** that complements firewalls and IDS/IPS.

#### **2. Why do honeypots have virtually zero false positives compared to traditional IDS?**

* A traditional Intrusion Detection System (IDS) monitors production traffic where thousands of legitimate users connect every second, making it hard to separate normal traffic from attacks (causing false positives).
* A honeypot has **no legitimate production purpose**—no real user or employee should ever connect to it. Therefore, **any connection or scan hitting a honeypot is unauthorized and suspicious by default**.

#### **3. Differentiate between Low-Interaction, Medium-Interaction, and High-Interaction Honeypots.**

| Feature | Low-Interaction Honeypot | High-Interaction Honeypot |
| --- | --- | --- |
| **How it works** | Emulates only basic network ports/banners (no real OS) | Runs a full, real operating system and real applications |
| **Examples** | **KFSensor**, **Honeyd** | **Honeynets**, GenIII Honeywall VMs |
| **Risk / Containment** | **Low risk** (attacker cannot compromise an underlying OS) | **High risk** (if breached, attacker can use it to pivot/attack others) |
| **Intelligence Gathered** | Limited (IP addresses, port scans, initial payloads) | Deep (full attacker commands, malware binaries, zero-day exploits) |
| **Maintenance** | Easy to deploy and maintain | Complex; requires strict sandboxing and frequent resets |

#### **4. Differentiate between Production Honeypots and Research Honeypots.**

* **Production Honeypots:** Deployed inside an organization's internal network alongside real servers to act as an early-warning tripwire, detect lateral movement by insiders/hackers, and distract attackers away from real databases.
* **Research Honeypots:** Deployed by universities, cybersecurity firms, and threat-intelligence teams on the public internet to study emerging malware strains, botnets, and zero-day attack patterns worldwide.

#### **5. What is the difference between a Server Honeypot and a Client Honeypot?**

* **Server Honeypot:** Passive decoy that waits for attackers to initiate connections to exposed ports (e.g., fake SSH, FTP, or HTTP servers).
* **Client Honeypot (Honeyclient):** Active decoy that mimics a vulnerable client (such as a web browser) and crawls suspicious websites to detect drive-by downloads and browser exploits.

#### **6. What is a Honeynet and a Honeywall?**

* **Honeynet:** A network of multiple high-interaction honeypots designed to simulate an entire enterprise network infrastructure (web server, database, Active Directory).
* **Honeywall:** The gateway/firewall placed in front of a honeynet that logs all inbound/outbound traffic and enforces **strict outbound rate-limiting/blocking** so a compromised honeypot cannot be used to attack external victims.

#### **7. What is a Honeytoken (or Honeyfile)?**

* A **honeytoken** is a fake digital asset—such as a decoy database record, fake AWS API key, dummy admin credential (`admin / P@ssw0rd123`), or a tracked file named `Passwords_2026.xlsx`—placed inside a system. Any access or use of that credential immediately triggers a breach alert.

#### **8. Name 5 popular Honeypot tools and what services they emulate.**

1. **KFSensor:** Windows-based multi-protocol IDS honeypot (HTTP, FTP, Telnet, SMTP, SMB).
2. **Cowrie (formerly Kippo):** Medium/high-interaction **SSH and Telnet** honeypot that logs brute-force credentials and shell commands.
3. **Dionaea:** Low-interaction honeypot designed to capture **malware payloads** over SMB, HTTP, FTP, and TFTP.
4. **Honeyd:** Open-source daemon that simulates entire virtual networks and TCP/IP stacks on Unix/Linux.
5. **Canarytokens / OpenCanary:** Lightweight multi-service honeypots and tripwire tokens.

#### **9. What are the biggest risks of deploying a Honeypot?**

1. **Compromise & Pivoting (Containment Failure):** If a high-interaction honeypot is not isolated in a VLAN/sandbox, attackers can take it over and launch attacks against internal company servers or external third parties.
2. **Fingerprinting / Detection:** Skilled attackers check system artifacts (such as default KFSensor/Cowrie banners, VM MAC addresses, or unrealistic latency) to recognize a honeypot and feed false data to defenders.
3. **Legal & Privacy Issues:** Capturing keystrokes or routing attacker traffic through external networks can trigger wiretapping or liability issues depending on jurisdiction.

#### **10. How do attackers detect (fingerprint) a Honeypot?**

* Checking for known default honeypot banners (e.g., `vsFTPd 2.3.4` or default KFSensor HTML pages).
* Testing incomplete protocol commands that a low-interaction emulator does not support.
* Checking virtualization signatures (`VMware`, `VirtualBox` MAC prefixes) or unrealistically fast/static responses.
