### Viva Questions & Answers: CAPTCHA Generation & Verification (Practical 2)

#### **1. What does CAPTCHA stand for, and who invented it?**

* **Full Form:** **C**ompletely **A**utomated **P**ublic **T**uring test to tell **C**omputers and **H**umans **A**part.
* **Inventors:** Coined and formalized in 2000–2003 by Luis von Ahn, Manuel Blum, Nicholas J. Hopper, and John Langford (building on early automated bot-filtering work at AltaVista by Andrei Broder, Mark Lillibridge, Martin Abadi, and Krishna Bharat).

#### **2. Why is CAPTCHA called a "Reverse Turing Test"?**

* In Alan Turing's original **Turing Test**, a **human evaluator** interacts with both a human and a computer to judge which one is human.
* In a **CAPTCHA**, a **computer program acts as the evaluator** administering a challenge to determine whether the responder is human—reversing the roles of judge and subject.

#### **3. Why is the character pool size equal to `62` in our program?**

* Because it combines three standard alphanumeric sets:
* **26** lowercase letters (`a–z`)
* **26** uppercase letters (`A–Z`)
* **10** numeric digits (`0–9`)
* $26 + 26 + 10 = \mathbf{62\text{ characters}}$.


* Using `rand() % 62` produces indices from `0` to `61`, giving $62^n$ possible combinations (for length $n = 6$, that is $62^6 \approx 56.8\text{ billion}$ unique strings).

#### **4. Why do we use `srand(time(0))` in C++, and what happens if we omit it?**

* Standard `rand()` generates a **pseudo-random** sequence from a starting seed.
* Without `srand(time(0))`, C++ defaults to `srand(1)`, generating the **exact same CAPTCHA string** every time the program executes. Passing `time(0)` seeds the generator with the current Unix timestamp (in seconds) so a different CAPTCHA appears on each run.

#### **5. How does Python's `ImageCaptcha` prevent bots from reading the text?**

* Simple plain-text CAPTCHAs in HTML can be read directly by a bot's DOM parser or basic **OCR (Optical Character Recognition)** software.
* `ImageCaptcha` renders the text into a distorted image using:
1. **Character warping, rotation, and overlapping**
2. **Random background speckle noise (dots)**
3. **Intersecting curved lines** drawn across the characters


* Human visual perception can easily separate foreground letters from background noise, whereas basic OCR algorithms fail to segment the characters.

#### **6. What is the difference between reCAPTCHA v1, v2, and v3?**

* **reCAPTCHA v1 (Retired):** Used two scanned words from old books/newspapers—one known word to verify the human, and one unknown word to help digitize archives.
* **reCAPTCHA v2:** Introduced the **"I'm not a robot"** checkbox (which tracks mouse trajectory and browser telemetry) and **image-grid challenges** (*"Select all squares with traffic lights"*).
* **reCAPTCHA v3 (Invisible):** Displays **no challenge at all** to the user. It runs silently in the background analyzing user behavior (scrolling, typing cadence, mouse movement, IP reputation) and returns a risk score between **`0.0`** (likely a bot) and **`1.0`** (likely a human).

#### **7. What is an Audio CAPTCHA, and why is it necessary?**

* An **Audio CAPTCHA** speaks a sequence of digits or words over background static/noise so blind or visually impaired users who rely on screen readers can verify they are human, ensuring compliance with web accessibility standards (**WCAG**).

#### **8. What security attacks does CAPTCHA prevent?**

* **Credential Stuffing & Brute-Force Logins:** Stops automated scripts from testing millions of stolen username/password pairs.
* **Fake Account Creation & Spam:** Prevents bots from registering thousands of spam email/social accounts or flooding blog comments.
* **Ticket & E-Commerce Scalping:** Stops bots from buying up limited concert tickets or flash-sale items in milliseconds.
* **Web Scraping:** Blocks automated crawlers from harvesting email addresses or proprietary data.

#### **9. Should CAPTCHA validation happen on the Client Side (JavaScript) or Server Side?**

* **Always on the Server Side.** If CAPTCHA verification is performed purely in client-side JavaScript, an attacker can simply bypass the browser UI and send direct HTTP `POST` requests to the server endpoint. The server must store the expected CAPTCHA token in the user's session, verify the submitted answer, and **immediately invalidate/expire** the token after one attempt to prevent replay attacks.

#### **10. Why do modern websites avoid ambiguous characters like `0`, `O`, `1`, `l`, and `I` in production CAPTCHAs?**

* In distorted fonts, digits like `0` and `1` look nearly identical to letters `O`, `l`, and `I`, causing high failure rates and frustration for genuine human users. Production systems often filter out ambiguous characters to balance security with usability.
