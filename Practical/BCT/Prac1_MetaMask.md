Here is the complete write-up and step-by-step execution guide for **Assignment No. 1 (Installation of MetaMask and Study Spending Ether per Transaction)**, completing the second half of the practical that was cut off in your lab manual.

---

### 1. Complete Step-by-Step Procedure

#### **Part A: Installing and Setting Up MetaMask**

1. **Install Extension:** Open Chrome/Brave, navigate to the Chrome Web Store, search for **MetaMask** (`metamask.io`), and click **Add to Chrome** → **Add Extension**.
2. **Create a Wallet:** Click the MetaMask fox icon in the browser toolbar, agree to the Terms of Use, and choose **Create a new wallet**.
3. **Set Local Password:** Create a strong password (minimum 8 characters) to unlock MetaMask on your browser.
4. **Backup Secret Recovery Phrase (SRP):** Reveal and record the **12-word BIP-39 mnemonic seed phrase** in exact order offline, then verify the missing words on the confirmation screen.
5. **Copy Wallet Address:** On the main dashboard, copy your 42-character Ethereum public address starting with `0x...`.

#### **Part B: Connecting to Ethereum Testnet & Claiming Test ETH**

1. **Enable Test Networks:** Click the **Network selector** in MetaMask → toggle **Show test networks** ON → select **Sepolia** (`Chain ID: 11155111`).
2. **Get Free Test Ether:** Visit a Sepolia faucet (such as **Google Cloud Web3 Faucet**, **Alchemy Sepolia Faucet**, or **Metana Sepolia Faucet**), paste your `0x...` address, and request test ETH (typically `0.05`–`0.06 SepoliaETH`).

#### **Part C: Sending Ether & Studying Gas Spent per Transaction**

1. **Create a Recipient Account:** Click `Account 1` → **Add account or hardware wallet** → **Add a new Ethereum account** (`Account 2`), copy its `0x...` address, and switch back to `Account 1`.
2. **Send a Transaction:** Click **Send**, paste `Account 2`'s address, enter `0.01 SepoliaETH`, and click **Next**.
3. **Inspect Gas Breakdown Before Confirming:** MetaMask displays:
* **Amount:** `0.01 ETH`
* **Estimated Gas Fee:** e.g., `0.0000315 ETH`
* **Total:** `0.0100315 ETH`


4. **Confirm & View on Block Explorer:** Click **Confirm**. Once the status changes from *Pending* to *Confirmed* under the **Activity** tab, click the transaction → **View on block explorer** (`sepolia.etherscan.io`).

---

### 2. Ether Spending Calculation (EIP-1559 Formula)

Ethereum measures gas prices in **Gwei**, where:

$$1\text{ ETH} = 10^9\text{ Gwei} = 10^{18}\text{ Wei}$$

Under the **EIP-1559** fee model, the total Ether deducted from your wallet is:

$$\text{Gas Fee (ETH)} = \text{Gas Used} \times (\text{Base Fee} + \text{Priority Fee})$$

$$\text{Total Ether Spent} = \text{Amount Sent} + \text{Gas Fee (ETH)}$$

#### **Sample Observation Table (For Lab Journal)**

| Observation Parameter | Simple ETH Transfer (`EOA → EOA`) | Smart Contract Call (e.g., Remix / Uniswap) |
| --- | --- | --- |
| **Network** | Sepolia Testnet (`Chain ID: 11155111`) | Sepolia Testnet (`Chain ID: 11155111`) |
| **Value Transferred** | `0.01 ETH` | `0.00 ETH` |
| **Gas Limit** | `21,000` units | `150,000` units |
| **Gas Used** | `21,000` units (`100%`) | `112,450` units (`74.9%`) |
| **Base Fee** | `1.2 Gwei` | `1.2 Gwei` |
| **Priority Fee (Tip)** | `0.3 Gwei` | `0.5 Gwei` |
| **Effective Gas Price** | `1.5 Gwei` | `1.7 Gwei` |
| **Transaction Fee Paid** | $21,000 \times 1.5\text{ Gwei} = 31,500\text{ Gwei} = \mathbf{0.0000315\text{ ETH}}$ | $112,450 \times 1.7\text{ Gwei} = \mathbf{0.000191165\text{ ETH}}$ |
| **Total Ether Spent** | **`0.0100315 ETH`** | **`0.000191165 ETH`** |

---

### 3. Complete Conclusion (For Your Journal)

> **Conclusion:** Hence, we have successfully installed and configured the MetaMask wallet extension, connected to the Ethereum Sepolia test network, executed test Ether transactions, and analyzed how Gas Limit, Gas Used, Base Fee, and Priority Fee determine the total Ether spent per transaction on Etherscan.

---

### 4. Expected Viva Questions & Answers

1. **What is MetaMask, and why is it called a non-custodial hot wallet?**
* MetaMask is a browser-based and mobile cryptocurrency wallet that interacts with Ethereum and EVM-compatible blockchains. It is **non-custodial** because private keys are encrypted and stored locally on the user's device rather than on a company server, and a **hot wallet** because it operates on an internet-connected device.


2. **What is the difference between a Hot Wallet and a Cold Wallet?**
* **Hot Wallet (MetaMask):** Internet-connected; convenient for frequent dApp transactions, though vulnerable to phishing/malware.
* **Cold Wallet (Ledger, Trezor):** Hardware wallet that keeps private keys completely offline and signs transactions physically on the device.


3. **Why does a standard ETH transfer always consume `21,000` gas?**
* A direct transfer between two Externally Owned Accounts (EOAs) only updates sender and receiver balances in Ethereum's global state without executing smart contract bytecode, which is fixed by the Ethereum protocol at **`21,000` gas units**.


4. **Explain Base Fee vs. Priority Fee in EIP-1559.**
* **Base Fee:** Dynamically adjusted per block based on network congestion and **burned** (permanently removed from circulation).
* **Priority Fee (Tip):** Paid directly to block validators to prioritize your transaction in the next block.


5. **What happens if a transaction runs out of gas (`Gas Limit` set too low)?**
* Execution halts with an **`Out of Gas`** error, all state changes are reverted, and **the gas fee consumed up to that point is still deducted** to compensate validators for computation performed.
