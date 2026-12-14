Since **Assignment No. 2 (STQA)** is also an **oral/viva-only** practical, the external examiner will typically ask you to:

1. **On-Paper ("Ditto") Task:** Write structured, formal **Test Cases** (in the 8-column IEEE table format) for **Gmail Inbox Functionality** or **Compose Mail Functionality** on paper.
2. **Oral Viva:** Answer scenario-based questions covering **Inbox vs. Compose test cases, CC vs. BCC behavior, Attachment boundary limits, Drafts/Sent workflows, UI/Responsiveness testing, and Black-Box techniques**.

---

### Part 1: On-Paper "Ditto" Task Preparation (8-Column Test Case Table)

If the external examiner tells you to write formal test cases for **Gmail Inbox & Compose Mail** on paper, draw this exact 8-column table cleanly:

#### **A. Formal Test Cases: Gmail Inbox Functionality**

| Test Case ID | Test Scenario | Pre-Condition | Test Steps | Test Data | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TC_INB_01** | Verify newly received unread email display & highlight *(Positive)* | User is logged into Gmail Inbox and receives a new email | 1. Open Gmail **Inbox**<br>

<br>2. Observe the top-most newly arrived email row | New email from `sender@gmail.com` | Unread email row appears **bold/highlighted** with Sender Name, Subject, 1-line body snippet, and timestamp. | Displayed bold with all details | **Pass** |
| **TC_INB_02** | Verify unread counter increment & decrement *(Positive)* | User has `N` unread emails in Inbox | 1. Note unread count next to **Inbox** (`N`)<br>

<br>2. Receive 1 new email<br>

<br>3. Click & open that email | `N = 5` unread emails | Count increases to `N+1` (`6`) on arrival and decreases back to `N` (`5`) when opened (marked read). | Unread count updated accurately | **Pass** |
| **TC_INB_03** | Verify attachment virus scan & download *(Functional / Security)* | Email with a file attachment is opened | 1. Open email containing attachment<br>

<br>2. Hover over attachment & click **Download** | File: `report.pdf` (`2 MB`) | System scans file for viruses/malware and downloads clean file locally. | Virus scan passed & file downloaded | **Pass** |
| **TC_INB_04** | Verify `CC` visibility vs. `BCC` privacy *(Security / Functional)* | Email sent with recipients in `To`, `CC`, and `BCC` | 1. Log in as the `To` recipient<br>

<br>2. Open the received email & expand recipient details | `To: a@gmail.com`<br>

<br>`CC: b@gmail.com`<br>

<br>`BCC: c@gmail.com` | `To` and `CC` addresses are visible; `BCC` address (`c@gmail.com`) is completely hidden. | `CC` visible; `BCC` hidden | **Pass** |
| **TC_INB_05** | Verify receiving email from non-Gmail domains *(Compatibility)* | Valid Gmail account is active | 1. Send email from Yahoo/Outlook to Gmail ID<br>

<br>2. Check Gmail **Inbox** | From: `user@yahoo.com` | Email arrives properly in Gmail Inbox with intact formatting. | Non-Gmail email received | **Pass** |

---

#### **B. Formal Test Cases: Gmail Compose Mail Functionality**

| Test Case ID | Test Scenario | Pre-Condition | Test Steps | Test Data | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TC_CMP_01** | Verify Compose modal & auto-complete suggestions *(Positive)* | User is logged into Gmail | 1. Click **Compose** button<br>

<br>2. Type first 3 letters of a saved contact in **To** field | Input: `gir` | Compose frame opens; dropdown suggests matching email addresses from contacts. | Compose frame & suggestions appeared | **Pass** |
| **TC_CMP_02** | Verify sending email & entry in **Sent** folder *(Positive)* | Compose modal is open | 1. Enter valid `To` ID, `Subject`, and body<br>

<br>2. Click **Send**<br>

<br>3. Open **Sent** folder | `To: test@gmail.com`<br>

<br>`Sub: STQA Test` | Toast *"Message sent"* displays; email appears in **Sent** folder and reaches recipient. | Email sent & logged in Sent | **Pass** |
| **TC_CMP_03** | Verify **Drafts** auto-save when closing without sending *(Functional)* | Compose modal has typed content | 1. Enter recipient, subject, and body<br>

<br>2. Click **X** (Save & close) without clicking Send<br>

<br>3. Open **Drafts** | `Sub: Incomplete Mail` | Unsent email is automatically saved and listed inside the **Drafts** folder. | Email saved in Drafts | **Pass** |
| **TC_CMP_04** | Verify attachment size boundary limit (`25 MB`) *(Negative / BVA)* | Compose modal is open | 1. Click **Attach files** (paperclip icon)<br>

<br>2. Select a file larger than `25 MB` | File: `video.mp4` (`30 MB`) | Direct attachment is blocked or automatically uploaded via **Google Drive link** warning. | Google Drive link prompt triggered | **Pass** |
| **TC_CMP_05** | Verify sending email with invalid recipient format *(Negative)* | Compose modal is open | 1. Enter invalid email syntax in `To` field<br>

<br>2. Click **Send** | `To: user@@gmail..com` | Error pop-up *"The address 'user@@gmail..com' in the 'To' field was not recognized"* blocks sending. | Validation error displayed | **Pass** |

---

### Part 2: Complete External Viva Question Bank (Assignment 2 — Inbox, Compose & UI/Security)

#### **Group 1: Gmail Inbox & Compose Functionality**

**Q1. What is the difference between `To`, `CC`, and `BCC` in email testing, and how do you test them?**

> **Ans:**
> * **`To`:** Primary recipient(s) expected to take action; visible to everyone.
> * **`CC` (Carbon Copy):** Secondary recipients kept informed; their email addresses are visible to all recipients.
> * **`BCC` (Blind Carbon Copy):** Hidden recipients; neither `To` nor `CC` nor other `BCC` recipients can see who was included in `BCC`.
> * **How to test:** Send a test mail with distinct addresses in `To`, `CC`, and `BCC`, then log into the `To` and `CC` inboxes to verify that `BCC` is absent from the visible recipient list and headers.
> 
> 

**Q2. How does Gmail handle attachments exceeding the `25 MB` limit during Compose Mail testing?**

> **Ans:** This is a classic **Boundary Value Analysis (BVA)** test case:
> * Files **up to `25 MB**` attach directly to the email as standard MIME attachments.
> * Files **greater than `25 MB**` trigger a notification and are automatically uploaded to **Google Drive**, inserting a shareable Drive link into the email body instead.
> 
> 

**Q3. Which file types are blocked as attachments in Gmail security testing, and why?**

> **Ans:** Executable and script files such as **`.exe`, `.bat`, `.cmd`, `.vbs`, `.js`, `.msi`, `.scr`, and `.ps1**` (even inside password-protected or nested `.zip` archives) are blocked by Gmail's malware filter to prevent ransomware and trojan execution on the recipient's machine.

**Q4. How do you test the "Undo Send" feature in Gmail Compose?**

> **Ans:** Send a test email $\rightarrow$ immediately click **Undo** on the bottom-left toast notification within the configured cancellation window (`5`, `10`, `20`, or `30` seconds) $\rightarrow$ verify the email is recalled before final SMTP dispatch and reopens in the Compose draft window.

**Q5. What is the difference between Archiving an email and Deleting an email in Gmail Inbox?**

> **Ans:**
> * **Archive:** Removes the `Inbox` label so the email is hidden from the main Inbox view, but it remains searchable under **All Mail** indefinitely.
> * **Delete:** Moves the email to the **Trash (Bin)** folder, where it stays for **30 days** before being permanently purged.
> 
> 

---

#### **Group 2: UI, Usability & Cross-Browser Testing**

**Q6. What is the difference between UI Testing and Usability Testing?**

> **Ans:**
> * **UI (User Interface) Testing:** Checks visual elements against design specs—alignment, font size, colors, icons, button states, broken images, and responsive layout across screen resolutions.
> * **Usability Testing:** Evaluates **ease of use and user experience**—how intuitively a real user can navigate, read error messages, use keyboard shortcuts (`Tab`, `Enter`), and complete tasks without confusion.
> 
> 

**Q7. What is Responsive Testing, and how do you perform it for Gmail?**

> **Ans:** Responsive testing verifies that the web application adapts cleanly to different viewport widths and devices (desktop `1920×1080`, tablet `768×1024`, mobile `375×812`) without horizontal scrollbars or overlapping elements. Testers verify this using **Browser DevTools (`F12` $\rightarrow$ Toggle Device Toolbar)** or real mobile devices.

**Q8. Why should a Login Page display a generic error like *"Incorrect username or password"* instead of *"Incorrect password"*?**

> **Ans:** Telling an attacker *"Incorrect password"* confirms that the entered username/email is valid (**Account Enumeration vulnerability**), allowing the attacker to focus brute-force attacks strictly on that confirmed account. A generic error hides whether the username exists.

**Q9. Why should Copy/Paste be disabled on sensitive Password / Confirm Password fields?**

> **Ans:** Disabling paste on **Confirm Password** forces users to re-type their password manually during sign-up so they don't accidentally paste a typo twice, and blocking copy from masked password fields prevents shoulder-surfing or clipboard-sniffing malware from stealing credentials.

**Q10. What is Cross-Browser Testing, and why is it critical for web apps like Gmail?**

> **Ans:** Testing the application across multiple browser engines (**Google Chrome/Edge [Blink]**, **Mozilla Firefox [Gecko]**, **Apple Safari [WebKit]**) to ensure JavaScript events, CSS layouts, cookies, and file uploads behave consistently everywhere.

---

#### **Group 3: Core STQA Concepts Examiners Connect to Assignment 2**

**Q11. How would you apply Boundary Value Analysis (BVA) to the Gmail Compose `Subject` or `Attachment` field?**

> **Ans:** If the attachment limit is **`25 MB`**:
> * `24.9 MB` (`Max - 1`): **Pass** (attaches directly)
> * `25.0 MB` (`Max`): **Pass** (attaches directly)
> * `25.1 MB` (`Max + 1`): **Triggers Google Drive link conversion**
> 
> 

**Q12. What is Ad-Hoc Testing vs. Exploratory Testing?**

> **Ans:**
> * **Ad-Hoc Testing:** Informal, unstructured testing performed without a formal test plan or documentation, relying on the tester's intuition to break the app.
> * **Exploratory Testing:** Simultaneous learning, test design, and test execution—the tester actively explores the application's behavior while taking structured notes on findings.
> 
> 

**Q13. What is Retesting vs. Regression Testing?**

> **Ans:**
> * **Retesting:** Re-executing a **failed test case** after the developer fixes that specific defect to verify the bug is resolved.
> * **Regression Testing:** Re-executing **previously passed test cases** across surrounding modules to verify that the bug fix did not introduce unintended side effects elsewhere.
> 
> 

**Q14. What is the difference between Alpha Testing and Beta Testing?**

> **Ans:**
> * **Alpha Testing:** Performed **in-house** at the developer's site by internal QA teams/employees before external release.
> * **Beta Testing:** Performed in a **real-world environment** by actual end users before general public launch to gather real-device feedback.
> 
> 

**Q15. What are Test Deliverables in STQA?**

> **Ans:** Documents and artifacts produced during the testing lifecycle: **Test Plan**, **Test Scenarios**, **Test Cases**, **Requirements Traceability Matrix (RTM)**, **Test Execution Report**, **Defect/Bug Report**, and **Test Summary Report**.
