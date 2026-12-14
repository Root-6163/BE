For **Assignment No. 3 (STQA)**—writing standardized test cases for a **Social Media Application / Website (e.g., Facebook / Instagram)**—here is your complete preparation for both your **on-paper ("ditto") task** and **external oral viva**.

---

### Part 1: On-Paper "Ditto" Task Preparation (Standard Excel Test Case Sheet)

If the external examiner gives you a blank sheet and asks you to design the **Excel Test Case Template** with sample test cases for a **Social Media Application (Facebook / Instagram)**, draw the standard metadata header block followed by the multi-module test case table below.

#### **A. Standard Template Header Block (Write at the Top of the Sheet)**

* **Project / Application Name:** Social Media Web & Mobile Application (e.g., Facebook / Instagram)
* **Test Designed By:** Girish Unde | **Test Designed Date:** 11-Dec-2026
* **Test Executed By:** Girish Unde | **Test Execution Date:** 11-Dec-2026

#### **B. Excel Test Case Table (Covers Registration, Login, Post Creation, Like/Comment, Friend Request & Privacy)**

| Test Case ID | Module Name | Priority | Test Title / Scenario | Pre-Conditions | Test Steps | Test Data | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TC_REG_01** | Registration | High | Verify new user sign-up with valid details *(Positive)* | User is on Sign-Up page & email is unregistered | 1. Enter First Name, Last Name, valid Email, Password & DOB (age $\ge 13$)<br>

<br>2. Click **Sign Up** | Email: `newuser@gmail.com`<br>

<br>DOB: `15-05-2003` | Account is created and OTP/verification link is sent to email. | Verification link sent | **Pass** |
| **TC_REG_02** | Registration | High | Verify age restriction check for underage user *(Negative)* | User is on Sign-Up page | 1. Fill all fields validly<br>

<br>2. Select DOB making age $< 13$ years<br>

<br>3. Click **Sign Up** | DOB: `10-08-2018` (Age 8) | System blocks registration and displays *"You must be at least 13 years old"* error. | Registration blocked with age error | **Pass** |
| **TC_LOG_03** | Login | High | Verify login with valid username/email & password *(Positive)* | Registered user account exists | 1. Enter registered Email & Password<br>

<br>2. Click **Log In** | Email: `user@gmail.com`<br>

<br>Pass: `Test@1234` | User is authenticated and redirected to the Home News Feed. | Redirected to News Feed | **Pass** |
| **TC_PST_04** | Create Post | High | Verify publishing a text + image post *(Positive)* | User is logged in on Home Feed | 1. Click **Create Post**<br>

<br>2. Type caption & attach a `.jpg` image (`2 MB`)<br>

<br>3. Click **Post** | Text: `"Hello World!"`<br>

<br>File: `photo.jpg` | Post appears immediately at the top of the user's timeline and followers' feeds. | Post published on feed | **Pass** |
| **TC_PST_05** | Create Post | Medium | Verify uploading unsupported file type / oversized video *(Negative)* | Create Post modal is open | 1. Click **Add Photo/Video**<br>

<br>2. Select an `.exe` file or video $> 4\text{ GB}$ | File: `setup.exe` | Upload is rejected with *"Unsupported file format"* validation error. | Invalid file rejected | **Pass** |
| **TC_INT_06** | Like & Comment | Medium | Verify liking and commenting on a friend's post *(Positive)* | Friend's public post is visible on feed | 1. Click **Like** button on post<br>

<br>2. Type text in **Comment** box & press `Enter` | Comment: `"Nice photo!"` | Like counter increments by `1`, icon highlights, and comment appears under post. | Like count +1 & comment visible | **Pass** |
| **TC_FRD_07** | Connections | Medium | Verify sending and accepting a Friend/Follow request *(Positive)* | User A and User B have active accounts | 1. User A searches User B & clicks **Add Friend**<br>

<br>2. User B logs in & clicks **Confirm** | Target: `User B` | Button updates to *Friends*; both users appear in each other's Friends list. | Connection established | **Pass** |
| **TC_PRV_08** | Privacy & Security | High | Verify "Only Me" post privacy visibility *(Security)* | User A creates a post with privacy set to **Only Me** | 1. User A publishes post with **Only Me**<br>

<br>2. Log in as User B (Friend) & view User A's profile | Privacy: `Only Me` | User B cannot see the private post on User A's timeline or search results. | Private post hidden from User B | **Pass** |

---

### Part 2: Complete External Viva Question Bank (Assignment 3 — Test Templates & Tools)

#### **Group 1: Standard Test Case Templates & Documentation**

**Q1. Why is a standardized Test Case Template important instead of writing informal notes?**

> **Ans:** A standard template ensures **consistency, repeatability, and traceability** across QA team members. It prevents ad-hoc testing (where critical scenarios get missed), simplifies peer review by business analysts/developers, and provides an auditable record of what was tested, with what data, and whether it passed or failed.

**Q2. Differentiate between Pre-Conditions, Dependencies, and Post-Conditions in a Test Case.**

> **Ans:**
> * **Pre-Conditions:** The state the system must be in *before* starting the test steps (e.g., *"User must have a registered account and be logged in"*).
> * **Dependencies:** Other test cases or modules that must pass first before this test can run (e.g., *Create Post* depends on *User Login* passing).
> * **Post-Conditions:** The expected state of the system *after* the test finishes executing (e.g., *"New post record is saved in the database and visible on the profile timeline"*).
> 
> 

**Q3. Why are `Test Designed By/Date` and `Test Executed By/Date` maintained as separate columns?**

> **Ans:** Because in real QA teams, one tester often designs and writes the test cases during the design phase, while another tester (or an automated runner) executes them later on a specific build date. Keeping them separate establishes clear accountability and tracks build history.

**Q4. Who decides the `Test Priority` (High/Medium/Low) in a Test Case Template, and why?**

> **Ans:** Test priority is typically set by the **Test Lead or Business Reviewer** based on business impact and risk. When release deadlines are tight, **High-priority** test cases (login, payments, core posting, security) are executed first, while **Low-priority** cosmetic UI cases are executed last.

**Q5. When should you fill in the `Actual Result`, `Status`, and `Defect ID` columns?**

> **Ans:** These columns are left blank during test case authoring and are populated **only during the Test Execution phase**. If the `Actual Result` deviates from the `Expected Result`, the `Status` is marked **Fail**, a bug is logged in a defect tracker (like Jira), and its unique **`Defect ID`** is linked in the sheet.

**Q6. What is the difference between an `Expected Result` and an `Actual Result`?**

> **Ans:**
> * **Expected Result:** What the software *should* do according to the SRS (Software Requirements Specification)—written *before* test execution.
> * **Actual Result:** What the software *actually did* when the tester ran the steps—recorded *during* test execution.
> 
> 

---

#### **Group 2: Test Case Management & Automation Tools (From Your Manual)**

**Q7. Why do organizations move from Excel sheets to Test Management Tools like TestRail or Testiny?**

> **Ans:** Excel sheets become hard to version-control when multiple testers edit simultaneously, lack real-time dashboards, and cannot automatically link failed test runs to bug trackers. Dedicated tools like **TestRail**, **Testiny**, and **Jira (Xray/Zephyr)** offer centralized repositories, real-time progress metrics, requirement traceability, and CI/CD integration.

**Q8. Briefly explain the three tools mentioned in your practical manual: TestRail, Katalon Platform, and Testiny.**

> **Ans:**
> * **TestRail:** A widely used web-based **Test Case Management tool** for organizing test suites, tracking manual/automated test runs, viewing QA dashboards/metrics, and integrating with Jira/GitHub.
> * **Katalon Platform:** An all-in-one **Test Automation tool** supporting Web, API, Mobile, and Desktop testing with Record-and-Playback (low-code) as well as Groovy/Java scripting.
> * **Testiny:** A lightweight, modern **Test Management tool** for small-to-mid-sized teams featuring tree-structured test organization, real-time browser sync, REST APIs, and Jira integration.
> 
> 

**Q9. What is the purpose of the `Automation? (Yes/No)` column in a Test Case Template?**

> **Ans:** Not every test case should be automated. That flag identifies stable, repetitive, high-value regression test cases (like Login or Feed Load) that are candidates for automation scripts (Selenium/Katalon), versus one-off exploratory or visual usability checks that stay manual.

**Q10. How do you know when you have written "enough" test cases for a Social Media website?**

> **Ans:** Using a **Requirements Traceability Matrix (RTM)** to ensure every functional and non-functional requirement in the SRS maps to at least one positive and one negative test case, combined with **Boundary Value Analysis (BVA)** and **Equivalence Partitioning** on all input fields (character limits, file sizes, age limits).
