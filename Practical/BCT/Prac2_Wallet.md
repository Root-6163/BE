Here is the clean, structured write-up, **Input/Output**, **step-by-step execution**, and **Viva Q&A** for **Assignment No. 2 (Create your own wallet using MetaMask for crypto transactions)**. *(Note: Like Assignment 1, this is a tool-based practical—no programming code is required).*

---

### 1. Input & Output (For Lab Journal & Practical Demo)

#### **Input**

1. **Platform / Browser:** Google Chrome, Brave, Firefox, or Edge browser (or Android/iOS MetaMask app).
2. **Wallet Setup Action:** Selecting **Create a new wallet** and accepting Terms of Use.
3. **Local Unlock Password:** User-defined password (minimum 8 characters) used to encrypt wallet keys locally in the browser.
4. **Seed Phrase Verification:** Re-entering/confirming the missing words from the generated **12-word Secret Recovery Phrase**.
5. **Network & Faucet Details (for testing crypto transactions):**
* Switching network to **Sepolia Testnet**
* Pasting the newly created wallet address into a Sepolia Faucet to receive free test ETH



#### **Output**

1. **Non-Custodial Crypto Wallet (`Account 1`):** Active Ethereum wallet interface ready for sending, receiving, and storing ETH, ERC-20 tokens, and NFTs.
2. **12-Word Secret Recovery Phrase (BIP-39):** Master cryptographic mnemonic backup phrase generated locally.
3. **42-Character Public Wallet Address:** Unique hexadecimal Ethereum address starting with `0x...` (e.g., `0x71C7656EC7ab88b098defB751B7401B5f6d8976F`) visible under `Account 1`.
4. **Account Balance Display:** Initially `0 ETH` (updates to e.g. `0.05 SepoliaETH` after requesting test tokens from a faucet).

---

### 2. Clean Step-by-Step Procedure (Fixing the Repeated Text in Your Manual)

1. **Install MetaMask Extension:** Open the Chrome Web Store, search for **MetaMask** (`metamask.io`), click **Add to Chrome**, and launch the extension.
2. **Start Wallet Creation:** Click **Create a new wallet** and agree to the Terms of Use.
3. **Create a Local Password:** Enter and confirm a strong password. This password encrypts your keys locally on that specific browser/device.
4. **Reveal & Backup Secret Recovery Phrase (SRP):**
* Click **Reveal Secret Recovery Phrase** to view your 12-word seed phrase.
* Write the 12 words down in exact order on paper and store them offline (never save screenshots or plain text files on cloud storage).


5. **Confirm Seed Phrase:** Fill in the missing words from your 12-word phrase and click **Confirm** to verify you backed it up properly.
6. **View Dashboard & Copy Address:** Your wallet opens to `Account 1` showing `0 ETH`. Click the `0x...` address at the top to copy your public wallet address to receive test Ether or ERC-20 tokens.
7. **Restore / Import Check (Optional Verification):** If you switch browsers or reinstall Chrome, click **Import an existing wallet** and enter the exact 12-word Secret Recovery Phrase to restore full access.

---

### 3. Expected Viva Questions & Answers

1. **What is a Cryptocurrency Wallet, and does it actually store your coins inside the browser?**
* No—cryptocurrencies live on the **blockchain ledger**, not inside the wallet app. A crypto wallet stores your **cryptographic private keys** (and public addresses), which prove ownership and allow you to digitally sign transactions to move funds on the blockchain.


2. **What is the difference between a Password, a Private Key, and a Secret Recovery Phrase (Seed Phrase)?**
* **Password:** Unlocks the MetaMask interface **locally on your current browser/device** only. If you forget it, you can reset it using your seed phrase.
* **Secret Recovery Phrase (12-word Seed Phrase):** The **master key** (BIP-39 standard) from which all accounts and private keys in your wallet are mathematically derived. Anyone with this phrase controls your wallet on any device.
* **Private Key:** A 64-character hexadecimal secret string controlling a **single specific account** (`Account 1`, `Account 2`, etc.).


3. **Why is MetaMask called an HD (Hierarchical Deterministic) Wallet?**
* Because a single **12-word Secret Recovery Phrase** deterministically generates an unlimited tree of public/private key pairs (`Account 1`, `Account 2`, `Account 3`...) in the exact same sequence whenever restored.


4. **What does "Non-Custodial" (Self-Custody) mean?**
* It means **only the user** holds the private keys and Secret Recovery Phrase. Unlike centralized exchanges (like Coinbase or Binance), MetaMask never stores your credentials on a server and cannot freeze your account or reset a lost seed phrase.


5. **What is the difference between Public Key, Private Key, and Wallet Address?**
* **Private Key:** Kept strictly secret; used to **sign** outgoing transactions.
* **Public Key:** Derived mathematically from the private key using Elliptic Curve Cryptography (`secp256k1`).
* **Wallet Address (`0x...`):** The last 20 bytes (40 hex characters) of the Keccak-256 hash of the public key—shared publicly like a bank account number to receive funds.


6. **What are ERC-20 and ERC-721 tokens?**
* **ERC-20:** The Ethereum technical standard for **fungible tokens** (interchangeable tokens like USDT, UNI, LINK).
* **ERC-721:** The Ethereum technical standard for **Non-Fungible Tokens (NFTs)**, where each token has a unique ID and ownership record.


7. **Why do we use Testnets (like Sepolia) in lab practicals instead of Ethereum Mainnet?**
* **Ethereum Mainnet** uses real ETH with real financial value for transactions and gas fees. **Testnets** (such as Sepolia) replicate Ethereum's exact behavior using free faucet tokens so developers and students can test wallets and smart contracts at zero cost.
