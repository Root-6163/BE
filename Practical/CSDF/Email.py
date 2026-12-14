import re
import email
from email import policy
from email.parser import BytesParser, Parser

# ==========================================================
# SAMPLE RAW EMAIL HEADER (Replace with your own .eml or header)
# ==========================================================
SAMPLE_RAW_HEADER = """Delivered-To: victim@example.com
Received: by 2002:a05:6402:1234:b0:456:7890:abcd with SMTP id x12csp987654eda;
        Fri, 11 Dec 2026 01:15:22 -0800 (PST)
Received: from mail-suspicious-relay.net (mail-suspicious-relay.net. [185.220.101.45])
        by mx.google.com with ESMTPS id k9si123456wra.101.2026.12.11.01.15.20
        for <victim@example.com>;
        Fri, 11 Dec 2026 01:15:21 -0800 (PST)
Authentication-Results: mx.google.com;
       dkim=fail header.i=@paypal.com header.s=selector1;
       spf=softfail (google.com: domain of transitioning support@paypal.com does not designate 185.220.101.45 as permitted sender) smtp.mailfrom=support@paypal.com;
       dmarc=fail (p=REJECT sp=REJECT dis=NONE) header.from=paypal.com
From: "PayPal Security Team" <support@paypal.com>
Reply-To: "Urgent Verification" <attacker-collect@proton-fake-mail.org>
To: victim@example.com
Subject: Urgent: Your Account Has Been Suspended!
Date: Fri, 11 Dec 2026 09:15:18 +0000
Message-ID: <20261211091518.98123@mail-suspicious-relay.net>
Return-Path: <bounce-trap@evil-server.ru>
X-Mailer: PHPMailer 6.5.0
Content-Type: text/plain; charset="UTF-8"

Dear Customer, click here to verify your account immediately.
"""


def analyze_email_header(raw_data, is_file=False):
    # Parse either from a .eml file or from a raw text string
    if is_file:
        with open(raw_data, "rb") as f:
            msg = BytesParser(policy=policy.default).parse(f)
    else:
        msg = Parser(policy=policy.default).parsestr(raw_data)

    print("=" * 65)
    print("          EMAIL FORENSIC HEADER ANALYSIS REPORT")
    print("=" * 65)

    # 1. Core Identity & Routing Fields
    fields = [
        "From", "To", "Subject", "Date",
        "Reply-To", "Return-Path", "Delivered-To",
        "Message-ID", "X-Mailer", "User-Agent", "X-Originating-IP"
    ]
    print("\n[1] BASIC HEADER METADATA:")
    for field in fields:
        value = msg.get(field)
        if value:
            print(f"  {field:<18}: {value}")

    # 2. Authentication Results (SPF, DKIM, DMARC)
    print("\n[2] EMAIL AUTHENTICATION CHECKS:")
    auth_results = msg.get_all("Authentication-Results", [])
    received_spf = msg.get("Received-SPF")
    if received_spf:
        print(f"  Received-SPF      : {received_spf}")
    if auth_results:
        for res in auth_results:
            for line in str(res).splitlines():
                print(f"  {line.strip()}")
    else:
        print("  No Authentication-Results header found.")

    # 3. Trace Routing Path ('Received' Headers - Bottom to Top = Origin to Destination)
    received_headers = msg.get_all("Received", [])
    print(f"\n[3] SERVER ROUTING HOPS ({len(received_headers)} hops found, shown Origin -> Destination):")
    ip_pattern = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
    extracted_ips = []

    # Reverse 'Received' headers so Hop 1 is the earliest recorded origin server
    for idx, hop in enumerate(reversed(received_headers), start=1):
        clean_hop = " ".join(str(hop).split())
        ips = ip_pattern.findall(clean_hop)
        extracted_ips.extend(ips)
        print(f"  Hop {idx}: {clean_hop}")
        if ips:
            print(f"         -> Extracted IPv4 Address(es): {', '.join(ips)}")

    # 4. Automated Forensic Spoofing & Phishing Indicators
    print("\n[4] FORENSIC ANOMALY & SPOOFING DETECTION:")
    warnings = []

    from_addr = str(msg.get("From", ""))
    reply_to = str(msg.get("Reply-To", ""))
    return_path = str(msg.get("Return-Path", ""))
    auth_combined = " ".join(str(a).lower() for a in auth_results)

    # Extract email addresses for comparison
    email_regex = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
    from_emails = email_regex.findall(from_addr)
    reply_emails = email_regex.findall(reply_to)
    return_emails = email_regex.findall(return_path)

    if from_emails and reply_emails and from_emails[0].lower() != reply_emails[0].lower():
        warnings.append(
            f"[ALERT] 'From' ({from_emails[0]}) does NOT match 'Reply-To' ({reply_emails[0]}) -> Strong Phishing Indicator!"
        )

    if from_emails and return_emails and from_emails[0].lower() != return_emails[0].lower():
        warnings.append(
            f"[ALERT] 'From' ({from_emails[0]}) does NOT match 'Return-Path' ({return_emails[0]}) -> Potential Envelope Spoofing!"
        )

    if "spf=fail" in auth_combined or "spf=softfail" in auth_combined:
        warnings.append("[ALERT] SPF Check FAILED -> Sender IP is not authorized by the claimed domain.")

    if "dkim=fail" in auth_combined:
        warnings.append("[ALERT] DKIM Signature FAILED -> Email was altered in transit or forged.")

    if "dmarc=fail" in auth_combined:
        warnings.append("[ALERT] DMARC Policy FAILED -> High likelihood of domain spoofing.")

    if warnings:
        for w in warnings:
            print(" ", w)
    else:
        print("  No obvious header spoofing anomalies detected.")

    print("=" * 65)


if __name__ == "__main__":
    # Option A: Analyze the built-in sample suspicious header
    analyze_email_header(SAMPLE_RAW_HEADER, is_file=False)

    # Option B: To analyze a real downloaded .eml file from Gmail ("Show original" -> "Download Original"):
    # analyze_email_header("sample_email.eml", is_file=True)

