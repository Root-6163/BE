In an oral/viva-only practical exam where the external examiner gives you a **written task ("ditto")** to perform on paper before the viva, they usually test two things:

1. **Paper Task ("Ditto"):** Giving you a sample raw email header and asking you to manually trace the path, extract specific forensic values, and decide if it is legitimate or spoofed—OR asking you to draw the Email Architecture diagram and write the step-by-step investigation procedure/algorithm.
2. **Oral Viva:** Rapid-fire conceptual and scenario-based questions on email protocols, header fields, authentication (SPF/DKIM/DMARC), and forensic techniques.

Below is complete preparation for **both** your **on-paper task** and your **external viva**.

---

## Part 1: On-Paper Task ("Ditto") Preparation

If the external examiner hands you a sheet or dictates a problem to solve on paper, it will almost certainly be one of these **three tasks**. Practice these exact formats so you can write them cleanly in 5 minutes.

### Task Type A: Manual Email Header Analysis on Paper (Most Common)

**What the examiner gives you:** A printed or dictated raw email header snippet like this:

```text
Delivered-To: student@college.edu
Received: by 2002:a05:6402:1a2b:: with SMTP id c14csp44120eda;
        Fri, 11 Dec 2026 04:30:10 -0800 (PST)
Received: from mail.promo-offers-xyz.com (unknown [192.168.45.99])
        by mx.google.com with ESMTPS id z8si99123wra.45
        for <student@college.edu>;
        Fri, 11 Dec 2026 04:30:08 -0800 (PST)
Authentication-Results: mx.google.com;
        spf=fail (google.com: domain of admin@sbi.co.in does not designate 192.168.45.99 as permitted sender);
        dkim=fail;
        dmarc=fail
From: "SBI Bank Alert" <admin@sbi.co.in>
Reply-To: "Verify KYC" <kyc-update@fake-sbi-help.net>
Return-Path: <bounce@promo-offers-xyz.com>
Subject: Urgent KYC Update Required
Date: Fri, 11 Dec 2026 12:30:05 +0000
Message-ID: <99887766@mail.promo-offers-xyz.com>

```

**How to write the solution on paper (structured table format):**

1. **Direction Rule (Write this line first—examiners love it):** *"Email headers are read from **bottom to top** to trace the chronological path from sender to receiver."*
2. **Extracted Evidence Table:**
* **Claimed Sender (`From`):** `admin@sbi.co.in` (SBI Bank Alert)
* **Actual Reply Destination (`Reply-To`):** `kyc-update@fake-sbi-help.net` *(Mismatch!)*
* **Envelope Sender (`Return-Path`):** `bounce@promo-offers-xyz.com` *(Mismatch!)*
* **Recipient (`Delivered-To`):** `student@college.edu`
* **Originating Server & IP (Bottom-most `Received`):** `mail.promo-offers-xyz.com` (`192.168.45.99`)
* **Receiving Server (Top `Received`):** `mx.google.com`
* **Message-ID Domain:** `@mail.promo-offers-xyz.com` (Does not match `sbi.co.in`)
* **Authentication Status:** `SPF = Fail`, `DKIM = Fail`, `DMARC = Fail`


3. **Forensic Verdict (Final 2 lines):**
* *"Verdict: **Spoofed Phishing Email.** The `From` address claims to be `sbi.co.in`, but the originating IP (`192.168.45.99`), `Return-Path`, `Reply-To`, and `Message-ID` belong to an unauthorized domain (`promo-offers-xyz.com`), and all three authentication checks (SPF, DKIM, DMARC) failed."*



---

### Task Type B: Draw & Label Email Architecture on Paper

If asked to explain how an email travels, draw this block diagram cleanly on your sheet:

```text
[Sender MUA] --(SMTP: Port 25/587)--> [Sender MTA] --(SMTP)--> [Receiver MTA] --(POP3: 110 / IMAP: 143)--> [Receiver MUA]
(e.g., Gmail/                          (Outbound Mail            (Inbound Mail                               (Recipient's
 Outlook)                               Server)                   Server + DNS MX Lookup)                     Inbox App)

```

* **Push Protocol:** SMTP (used in Stage 1: MUA $\rightarrow$ MTA, and Stage 2: MTA $\rightarrow$ MTA).
* **Pull Protocol:** POP3 / IMAP4 (used in Stage 3: MTA $\rightarrow$ Receiver MUA).

---

### Task Type C: Write the Algorithm / Python Logic on Paper

If asked to write the program/algorithm on paper without a PC, write these 6 concise steps + core Python snippet:

1. Import `email` (`BytesParser`, `policy`) and `re` (Regular Expressions) modules in Python.
2. Open the `.eml` file in binary read mode (`"rb"`) and parse it into a message object.
3. Extract key header fields: `From`, `To`, `Subject`, `Date`, `Reply-To`, `Return-Path`, `Message-ID`, and `Authentication-Results`.
4. Fetch all `Received` headers using `msg.get_all('Received')` and reverse the list (`reversed()`) to trace hops from **Origin $\rightarrow$ Destination**.
5. Use Regex (`\b(?:\d{1,3}\.){3}\d{1,3}\b`) to extract IPv4 addresses from each hop.
6. Compare `From` vs. `Reply-To` / `Return-Path` and check `SPF`/`DKIM`/`DMARC` status to flag spoofing.

---

## Part 2: Complete External Viva Question Bank (25 Q&As)

### Group 1: Core Concepts & Email Architecture

**Q1. What is Email Forensics, and why is it needed?**

> **Ans:** Email forensics is the process of collecting, preserving, and analyzing email headers, message bodies, attachments, and server logs to trace the true sender, routing path, timestamps, and intent behind cybercrimes such as phishing, email spoofing, spamming, mail bombing, and business email compromise (BEC).

**Q2. Explain the three main components of Email Architecture.**

> **Ans:**
> 1. **MUA (Mail User Agent):** The client software used to compose, send, and read emails (e.g., Gmail web app, Microsoft Outlook, Thunderbird).
> 2. **MTA (Message Transfer Agent):** Mail servers that route and relay emails across the internet using SMTP (e.g., Postfix, Sendmail, Gmail SMTP servers).
> 3. **MAA (Message Access Agent):** The protocol/agent used by the recipient's client to pull emails from their mail server inbox using POP3 or IMAP4.
> 
> 

**Q3. Why is SMTP called a "Push" protocol while POP3 and IMAP are called "Pull" protocols?**

> **Ans:** **SMTP** actively *pushes* an email from the sender's client to the sending server and across to the receiving mail server. Once the email sits in the recipient's mailbox on the server, the recipient's client must actively connect and *pull* (fetch) the message down using **POP3** or **IMAP4**.

**Q4. Differentiate between POP3 and IMAP4 (with port numbers).**

> **Ans:**
> * **POP3 (Post Office Protocol v3 — Port 110, SSL Port 995):** Downloads emails to a single local device and typically deletes them from the server; changes do not sync across devices.
> * **IMAP4 (Internet Message Access Protocol v4 — Port 143, SSL Port 993):** Keeps emails stored on the server and synchronizes folders, read/unread status, and deletions across multiple devices (phone, laptop, web).
> 
> 

**Q5. What is the role of DNS and MX Records in email delivery?**

> **Ans:** When a sending MTA needs to deliver an email to `user@gmail.com`, it queries **DNS** for the **MX (Mail Exchange) record** of `gmail.com` to discover the exact hostname and IP address of Google's inbound mail servers.

---

### Group 2: Deep-Dive into Email Headers (Examiner's Favorite Area)

**Q6. In which order do we read `Received` lines in an email header, and why?**

> **Ans:** We always read `Received` lines from **bottom to top**. Every MTA server that handles the email prepends (adds) its own `Received` timestamp and IP stamp at the **top** of the header. Therefore, the **bottom-most `Received` line** represents the earliest hop (closest to the true sender), while the top-most line represents the recipient's own server.

**Q7. Can a hacker forge/spoof the `Received` headers?**

> **Ans:** An attacker can insert fake `Received` lines *below* their own server before injecting the email, **but they cannot forge the `Received` stamp added by the legitimate receiving server (like `mx.google.com`)**. Investigators look at the first `Received` line added by a **trusted** server (reading bottom-to-top) to find the true external IP address that connected to it.

**Q8. What is the difference between `From`, `Return-Path`, and `Reply-To`?**

> **Ans:**
> * **`From`:** The display name and email address shown to the victim in their inbox (easily spoofed).
> * **`Return-Path` (Envelope Sender / Mail-From):** The actual address where bounced/undeliverable email notifications are sent by mail servers.
> * **`Reply-To`:** The address that receives your response when you hit "Reply." In phishing attacks, `From` mimics a trusted bank while `Reply-To` points to the attacker's inbox.
> 
> 

**Q9. What is `Message-ID`, and what forensic value does it hold?**

> **Ans:** Defined under **RFC 2822**, `Message-ID` is a globally unique identifier assigned to every email by the originating mail server (e.g., `<unique_string@domain.com>`). Even if an attacker spoofs the `From` header, the domain part after `@` in the `Message-ID` often leaks the actual server or bulk-mailing tool that generated the message.

**Q10. What do `X-Mailer` and `X-Originating-IP` reveal?**

> **Ans:** Headers starting with `X-` are non-standard extension headers. `X-Mailer` (or `User-Agent`) identifies the exact software/script used to send the email (e.g., `PHPMailer 6.5`, `Microsoft Outlook 16`), while `X-Originating-IP` reveals the actual client IP address of the user who composed the message in webmail.

**Q11. What is MIME, and why is it visible in email headers?**

> **Ans:** **MIME (Multipurpose Internet Mail Extensions)** extends basic ASCII email so messages can carry non-ASCII text (UTF-8), HTML formatting, images, audio, and file attachments (`Content-Type: multipart/mixed`, `Content-Transfer-Encoding: base64`).

---

### Group 3: Email Authentication & Anti-Spoofing Protocols

**Q12. Explain SPF, DKIM, and DMARC in simple terms.**

> **Ans:** They are the three pillars of email security stored as DNS TXT records:
> 1. **SPF (Sender Policy Framework):** Checks **WHO** is allowed to send. It verifies whether the sending server's IP address is listed in the domain owner's authorized DNS SPF record.
> 2. **DKIM (DomainKeys Identified Mail):** Checks **INTEGRITY**. The sending server attaches a cryptographic digital signature (signed with its private key) to the email; the receiver verifies it using the sender's public key in DNS to ensure the email was not tampered with in transit.
> 3. **DMARC (Domain-based Message Authentication, Reporting, and Conformance):** Checks **ALIGNMENT & POLICY**. It ensures the visible `From` domain aligns with SPF/DKIM and instructs the receiving server what to do if both fail (`p=none`, `p=quarantine` to spam, or `p=reject` to block).
> 
> 

**Q13. If an email has `SPF = Pass`, does it guarantee the email is NOT a phishing attack?**

> **Ans:** **No.** SPF only validates the `Return-Path` (envelope sender), not the visible `From` header. An attacker can register their own domain (`evil-domain.com`), set up a valid SPF record for it, and still spoof the visible `From` header as `support@bank.com`. That is why **DKIM** and **DMARC alignment** are required.

---

### Group 4: Cybercrimes, Investigation Techniques & Tools

**Q14. Differentiate between Email Spoofing, Phishing, Spear Phishing, and Mail Bombing.**

> **Ans:**
> * **Email Spoofing:** Forging the sender header so an email appears to come from someone else.
> * **Phishing:** Mass-sent deceptive emails tricking victims into clicking malicious links or revealing credentials/OTPs.
> * **Spear Phishing / Whaling:** Highly targeted phishing aimed at a specific individual or high-profile executive (CEO/CFO) using personalized research.
> * **Mail Bombing (Mail Storm):** Flooding a target's inbox with thousands of automated emails to crash the server or bury an important security alert (such as a bank transfer notification).
> 
> 

**Q15. Once you extract the attacker's IP address from the header, how do you trace the person behind it?**

> **Ans:**
> 1. Perform a **WHOIS** and **IP Geolocation / AbuseIPDB** lookup on the IP address to identify the **ISP (Internet Service Provider)** or hosting provider that owns that IP block.
> 2. Note the exact **UTC timestamp** from the `Received` header.
> 3. Law enforcement serves a legal notice/subpoena to that ISP to match the IP address + exact timestamp against their DHCP/NAT logs to identify the subscriber.
> 
> 

**Q16. What are the common file formats encountered in Email Forensics?**

> **Ans:**
> * **`.eml`:** Single plain-text email message file (RFC 822 format) containing full headers, body, and Base64 attachments.
> * **`.mbox`:** Single concatenated text file storing an entire mailbox of emails sequentially (used by Google Takeout and Mozilla Thunderbird).
> * **`.pst` / `.ost`:** Proprietary Microsoft Outlook storage files holding emails, calendars, and contacts.
> 
> 

**Q17. Name 5 Email Forensics & Header Analysis tools.**

> **Ans:**
> 1. **Google Admin Toolbox Messageheader** (Web)
> 2. **MxToolbox Email Header Analyzer** (Web)
> 3. **Aid4Mail / MailXaminer** (Dedicated forensic tools)
> 4. **EnCase Forensic / AccessData FTK** (Full digital forensic suites)
> 5. **Python `email` & `mailbox` libraries** (Custom forensic scripting)
> 
> 

**Q18. What is the very first step in any Digital/Email Forensic Investigation?**

> **Ans:** **Evidence Preservation & Chain of Custody**—creating a forensic bit-stream copy/export of the original email (`.eml`/`.mbox`) and computing its cryptographic hash (**SHA-256 / MD5**) so you can prove in court that the evidence was never altered during analysis.

---

### Quick Last-Minute Checklist Before Entering the Lab

* Know how to open a raw header in Gmail: **Open Email $\rightarrow$ Three Dots (`⋮`) $\rightarrow$ Show Original**.
* Remember the golden rule: **Read `Received` headers from BOTTOM to TOP**.
* Remember the port numbers: **SMTP = 25 / 587**, **POP3 = 110 / 995**, **IMAP = 143 / 993**.
