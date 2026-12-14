Since your **STQA (Software Testing and Quality Assurance)** practical is **oral/viva-only**, the external examiner will focus on two things:

1. **On-Paper ("Ditto") Task:** Asking you to write 5–8 formal **Test Cases** (with exact columns like `Test Case ID`, `Test Scenario`, `Test Steps`, `Test Data`, `Expected Result`, `Actual Result`, `Status`) for the Gmail Login or Sign-Up page on paper.
2. **Oral Viva:** Testing your understanding of **Test Scenario vs. Test Case**, **Positive vs. Negative Testing**, **Black-Box Testing techniques (BVA, ECP)**, **Functional vs. Non-Functional Testing**, and **STLC / Defect Life Cycle**.

---

### Part 1: On-Paper "Ditto" Task Preparation (Standard IEEE Test Case Format)

If the external examiner asks you to write formal **Test Cases for the Gmail Login Page** on paper, never just write one-line sentences—draw this exact **8-column Test Case Template**:

| Test Case ID | Test Scenario | Pre-Condition | Test Steps | Test Data | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TC_01** | Verify login with valid email & valid password *(Positive)* | User has a valid Gmail account & browser is open | 1. Go to `mail.google.com` |  |  |  |  |



2. Enter valid email & click **Next**



3. Enter valid password & click **Next** | Email: `user@gmail.com`



Pass: `Valid@123` | User is authenticated and redirected to the Gmail Inbox. | User redirected to Gmail Inbox | **Pass** |
| **TC_02** | Verify login with valid email & invalid password *(Negative)* | User is on the password screen | 1. Enter valid email & click **Next**



2. Enter wrong password & click **Next** | Email: `user@gmail.com`



Pass: `Wrong@999` | System blocks login and displays *"Wrong password. Try again or click Forgot password."* | Error message displayed as expected | **Pass** |
| **TC_03** | Verify login with unregistered / invalid email format *(Negative)* | User is on the Gmail login page | 1. Enter invalid/non-existent email



2. Click **Next** | Email: `abc@@gmail` or `nouser999@gmail.com` | System displays *"Couldn't find your Google Account"* or *"Enter a valid email"*. | Validation error displayed | **Pass** |
| **TC_04** | Verify login with blank email field *(Negative)* | User is on the Gmail login page | 1. Leave email/phone field empty



2. Click **Next** | Email: `""` (Blank) | Field highlights in red and displays *"Enter an email or phone number"*. | Error message displayed | **Pass** |
| **TC_05** | Verify password masking & "Show password" toggle *(Functional / UI)* | User is on the password screen | 1. Type characters in password box



2. Click **Show password** checkbox | Pass: `Secret@123` | Characters appear masked (`••••••`) by default and become readable when checked. | Masking & toggle worked properly | **Pass** |
| **TC_06** | Verify session security on browser **Back** button after logout *(Security / Negative)* | User logged in and then clicked **Sign out** | 1. Log out of Gmail



2. Click browser **Back ($\leftarrow$)** button | N/A | User should NOT enter the inbox; login screen must remain displayed. | Login screen remained | **Pass** |
| **TC_07** | Verify resistance against SQL Injection in email field *(Security / Negative)* | User is on the Gmail login page | 1. Enter SQL payload in email box



2. Click **Next** | Email: `' OR '1'='1` | Input is sanitized/rejected with *"Enter a valid email"* without database error. | Payload rejected safely | **Pass** |

---

### Part 2: Complete STQA Oral Viva Question Bank (25 Q&As)

#### **Group 1: Core Concepts (Test Scenario vs. Test Case)**

**Q1. What is the difference between a Test Scenario and a Test Case?**

> **Ans:**
> * **Test Scenario ("What to test"):** A high-level, one-line description of a functionality or user journey to be tested (e.g., *"Verify Gmail login functionality"*). One test scenario can have multiple test cases.
> * **Test Case ("How to test"):** A detailed, step-by-step document containing exact **Test Steps, Pre-conditions, Test Data, Expected Result, and Actual Result** to verify one specific condition (e.g., testing valid login vs. blank password).
> 
> 

**Q2. What is the difference between Positive Testing and Negative Testing?**

> **Ans:**
> * **Positive Testing:** Testing the application with **valid inputs** to verify it works as expected when users follow the normal path (e.g., entering a valid Gmail ID and password).
> * **Negative Testing:** Testing the application with **invalid, unexpected, or missing inputs** to ensure it handles errors gracefully without crashing (e.g., leaving the email blank, entering a wrong password, or entering SQL injection strings).
> 
> 

**Q3. What are the standard fields/attributes of a formal Test Case (IEEE 829 standard)?**

> **Ans:** Test Case ID, Module/Feature Name, Test Scenario/Title, Pre-conditions, Test Steps, Test Data, Expected Result, Actual Result, Status (`Pass`/`Fail`), and Remarks/Defect ID.

**Q4. Why do we write test cases for a simple login page when it only has two input fields?**

> **Ans:** Even though a login page has few UI controls, it is the **security gateway and first impression** of the application. It requires testing functional logic, input validation, session/cookie handling, cross-browser compatibility, response time, and security vulnerabilities like SQL injection and brute-force attacks.

---

#### **Group 2: Functional vs. Non-Functional Testing**

**Q5. Differentiate between Functional Testing and Non-Functional Testing with examples from Gmail.**

> **Ans:**
> * **Functional Testing** verifies **what** the system does against functional requirements (e.g., clicking *Next*, validating password, *Forgot Password* flow, *Remember Me*).
> * **Non-Functional Testing** verifies **how well** the system performs under various conditions (e.g., **Performance:** login completes within 2 seconds; **Security:** HTTPS/SSL encryption, SQL injection protection; **Usability:** clear error messages, tab-key navigation; **Compatibility:** works on Chrome, Firefox, Android, and iOS).
> 
> 

**Q6. Explain the security test cases applicable to a Login Page.**

> **Ans:**
> 1. **HTTPS / SSL Verification:** Ensuring credentials are encrypted in transit over TLS/HTTPS.
> 2. **Password Masking:** Ensuring passwords are hidden (`••••`) and cannot be copied from the field.
> 3. **SQL Injection & XSS:** Entering `' OR 1=1 --` or `<script>` tags to verify input sanitization.
> 4. **Session Timeout & Back-Button Check:** Ensuring inactive sessions expire automatically and pressing the browser **Back** button after logout does not reopen the inbox.
> 5. **Account Lockout / Rate Limiting:** Blocking or triggering CAPTCHA after multiple consecutive failed password attempts to stop brute-force attacks.
> 
> 

**Q7. What is the difference between Verification and Validation?**

> **Ans:**
> * **Verification ("Are we building the product right?"):** Static checking of documents, designs, and code without executing the software (reviews, walkthroughs, inspections).
> * **Validation ("Are we building the right product?"):** Dynamic testing by executing the actual software with test cases to check if it meets user needs.
> 
> 

**Q8. What is the difference between Quality Assurance (QA) and Quality Control (QC)?**

> **Ans:**
> * **QA (Process-oriented / Preventive):** Focuses on improving the software development process so defects are prevented before they occur (e.g., coding standards, reviews).
> * **QC (Product-oriented / Detective):** Focuses on inspecting and testing the finished product to detect and fix defects before release.
> 
> 

---

#### **Group 3: Black-Box Test Design Techniques (Frequently Asked in Viva)**

**Q9. What is Black-Box Testing, and what are its main techniques?**

> **Ans:** **Black-Box Testing** tests software functionality based on inputs and outputs **without looking at the internal source code**. Its key techniques are:
> 1. **Equivalence Class Partitioning (ECP)**
> 2. **Boundary Value Analysis (BVA)**
> 3. **Decision Table Testing**
> 4. **State Transition Testing**
> 
> 

**Q10. Explain Equivalence Class Partitioning (ECP) and Boundary Value Analysis (BVA) using a Password field example.**

> **Ans:** Suppose Gmail requires a password length between **8 and 20 characters**:
> * **Equivalence Class Partitioning (ECP):** Divides inputs into valid and invalid groups so one representative from each group tests the whole class:
> * Invalid Class 1: `< 8` characters (e.g., `5` chars)
> * Valid Class: `8–20` characters (e.g., `12` chars)
> * Invalid Class 2: `> 20` characters (e.g., `25` chars)
> 
> 
> * **Boundary Value Analysis (BVA):** Tests right at the edges where bugs occur most often (`min - 1`, `min`, `min + 1`, `max - 1`, `max`, `max + 1`):
> * Test lengths: **`7` (Invalid), `8` (Valid), `9` (Valid), `19` (Valid), `20` (Valid), `21` (Invalid)**.
> 
> 
> 
> 

**Q11. What is State Transition Testing in the context of a Login Page?**

> **Ans:** It tests how the system changes state based on valid or invalid inputs—for example, transitioning from *Logged Out* $\rightarrow$ *Attempt 1 Failed* $\rightarrow$ *Attempt 2 Failed* $\rightarrow$ *Attempt 3 Failed* $\rightarrow$ *Account Temporarily Locked / CAPTCHA Required*.

---

#### **Group 4: Testing Types, STLC & Defect Management**

**Q12. What are the phases of STLC (Software Testing Life Cycle)?**

> **Ans:**
> 1. **Requirement Analysis**
> 2. **Test Planning**
> 3. **Test Case Design & Development**
> 4. **Test Environment Setup**
> 5. **Test Execution**
> 6. **Test Cycle Closure**
> 
> 

**Q13. What is the difference between Smoke Testing and Sanity Testing?**

> **Ans:**
> * **Smoke Testing:** Shallow and wide testing on a new build to verify that critical core features work (e.g., does the Gmail login page load and accept a valid login?) before accepting the build for deeper testing.
> * **Sanity Testing:** Narrow and deep testing performed after minor bug fixes or updates to verify that the specific fix works and did not break related functionality.
> 
> 

**Q14. What is Regression Testing?**

> **Ans:** Re-running existing test cases after a code change, bug fix, or new feature addition to confirm that previously working functionality has not been broken.

**Q15. Explain the difference between Defect Severity and Defect Priority (with examples).**

> **Ans:**
> * **Severity:** Technical impact of the bug on system functionality (decided by the **Tester**).
> * **Priority:** Business urgency of fixing the bug (decided by the **Product Manager / Lead**).
> * **Examples:**
> * *High Severity, Low Priority:* Login page crashes only on an obsolete browser like Internet Explorer 6.
> * *Low Severity, High Priority:* Company logo or "Google" spelling is misspelled on the main Gmail login page (easy cosmetic fix, urgent brand impact).
> 
> 
> 
> 

**Q16. Walk through the Defect (Bug) Life Cycle.**

> **Ans:** **New** $\rightarrow$ **Assigned** $\rightarrow$ **Open** $\rightarrow$ **Fixed** $\rightarrow$ **Pending Retest** $\rightarrow$ **Retest** $\rightarrow$ **Verified & Closed** *(or **Reopened** if the bug still persists; or marked **Deferred / Rejected / Duplicate** during triage)*.

**Q17. What is RTM (Requirements Traceability Matrix)?**

> **Ans:** A mapping table that links every business/software requirement (`REQ_ID`) to its corresponding test cases (`TC_ID`) to ensure **100% test coverage** and verify that no requirement is missed.

**Q18. What is the difference between Error, Defect (Bug), and Failure?**

> **Ans:**
> * **Error:** A human mistake made by a developer in the code.
> * **Defect / Bug:** The flaw or deviation found in the software during testing due to that error.
> * **Failure:** When the software malfunctions in production/execution when used by an end user.
> 
>
