This assignment is a **report-based practical** (no code, terminal, or Remix execution required). Below is a complete, structured **Survey Report** ready for your lab journal, followed by **Viva Questions & Answers**.

---

## Survey Report: Types of Blockchains and Real-Time Use Cases

### 1. Introduction to Blockchain Technology

A **Blockchain** is a decentralized, distributed, and immutable digital ledger that records transactions across a peer-to-peer network of computers (nodes). Transactions are grouped into **blocks**, and each block is cryptographically linked to the previous block using a **SHA-256 / Keccak-256 hash**, forming a tamper-evident chain. Because every node maintains a synchronized copy of the ledger and validates new blocks via a **consensus mechanism** (such as Proof of Work or Proof of Stake), no single party can alter historical records or double-spend digital assets.

---

### 2. Classification / Types of Blockchains

Blockchains are categorized into four primary architectures based on network access permissions, governance, and consensus control:

#### **A. Public Blockchain (Permissionless)**

* **Architecture & Governance:** Completely open, decentralized network with zero access restrictions. Anyone with an internet connection can read the ledger, submit transactions, run a node, and participate in consensus.
* **Consensus Mechanisms:** Proof of Work (PoW), Proof of Stake (PoS).
* **Advantages:** Maximum transparency, censorship resistance, high security through broad decentralization.
* **Limitations:** Lower transaction throughput (TPS), higher latency, and higher energy or gas costs.
* **Real-World Examples:** **Bitcoin**, **Ethereum**, **Solana**.

#### **B. Private Blockchain (Permissioned)**

* **Architecture & Governance:** Controlled by a **single organization** that acts as a central authority to grant read/write permissions and approve validator nodes.
* **Consensus Mechanisms:** Practical Byzantine Fault Tolerance (PBFT), Raft, Proof of Authority (PoA).
* **Advantages:** High transaction speed (thousands of TPS), low latency, strict data privacy, and zero cryptocurrency gas fees.
* **Limitations:** Centralized trust model; vulnerable if the controlling organization acts maliciously.
* **Real-World Examples:** **Hyperledger Fabric** (single-org deployments), **Multichain**, **Monax**.

#### **C. Consortium Blockchain (Federated)**

* **Architecture & Governance:** A semi-decentralized hybrid governed by a **group of pre-selected organizations** (such as banks, hospitals, or shipping companies) rather than a single entity. Validator nodes are chosen by consensus among consortium members.
* **Consensus Mechanisms:** PBFT, Tendermint, Proof of Authority (PoA), Raft.
* **Advantages:** Eliminates single-entity monopoly while preserving enterprise privacy, fast settlement, and regulatory compliance.
* **Limitations:** Complex multi-party governance and onboarding agreements.
* **Real-World Examples:** **R3 Corda** (banking), **Energy Web Foundation**, **IBM Food Trust** (Hyperledger Fabric consortium).

#### **D. Hybrid Blockchain**

* **Architecture & Governance:** Combines a private, permissioned ledger for sensitive internal records with a public blockchain anchor for verifiable cryptographic proof.
* **Real-World Examples:** **Dragonchain**, **XinFin (XDC Network)**.

---

### 3. Comparative Matrix of Blockchain Types

| Parameter | Public Blockchain | Private Blockchain | Consortium Blockchain |
| --- | --- | --- | --- |
| **Access Control** | Open to anyone (Permissionless) | Restricted to single org (Permissioned) | Restricted to vetted member orgs |
| **Governance** | Decentralized community | Single central organization | Group of partner organizations |
| **Transaction Speed** | Slow (7–30 TPS on L1) | Very Fast (1,000–10,000+ TPS) | Fast (1,000+ TPS) |
| **Transparency** | Fully public ledger | Confidential / internal only | Shared among consortium members |
| **Consensus** | PoW, PoS | Raft, PBFT, PoA | PBFT, PoA, Tendermint |
| **Immutability** | Near-impossible to tamper | Can be rolled back by owner | Tamper-resistant across members |
| **Examples** | Bitcoin, Ethereum | Hyperledger Fabric | R3 Corda, IBM Food Trust |

---

### 4. Real-Time Industry Use Cases

1. **Supply Chain Management & Provenance:**
* **Problem:** Counterfeit goods, opaque multi-tier suppliers, and slow contamination recalls.
* **Solution:** Recording every handoff (farm → factory → port → retail) on an immutable ledger creates end-to-end traceability.
* **Real-Time Example:** **Walmart & IBM Food Trust** track leafy greens and mangoes from farm to store shelf in **2.2 seconds** instead of 7 days.


2. **Cross-Border Payments & Financial Settlement:**
* **Problem:** Traditional SWIFT international wire transfers take 2–5 business days and charge high intermediary fees.
* **Solution:** Blockchain networks settle cross-border transfers peer-to-peer in seconds with cryptographic finality.
* **Real-Time Example:** **RippleNet (XRP)** and **J.P. Morgan Onyx** settle multi-currency institutional payments in real time.


3. **Digital Identity & KYC/AML Compliance:**
* **Problem:** Repeatedly submitting sensitive passport/Aadhaar documents to every bank or service creates honeypots for data breaches.
* **Solution:** Self-Sovereign Identity (SSI) stores cryptographic attestations on-chain so users prove eligibility without exposing raw documents.
* **Real-Time Example:** **Polygon ID** and **Microsoft Entra Verified ID** enable zero-knowledge KYC verification.


4. **Healthcare & Electronic Health Records (EHR):**
* **Problem:** Fragmented patient records across hospitals and unauthorized medical data tampering.
* **Solution:** Patient-controlled cryptographic keys grant doctors time-bound, auditable access to medical histories while preventing fake drug distribution.
* **Real-Time Example:** **MedRec** (MIT) and **MediLedger** (pharmaceutical track-and-trace).


5. **Internet of Things (IoT) & Edge Security:**
* **Problem:** Centralized IoT cloud servers create single points of failure and allow spoofing of sensor telemetry.
* **Solution:** Smart contracts authenticate IoT devices and log tamper-proof sensor readings (temperature, GPS, energy usage) automatically.
* **Real-Time Example:** **Helium Network** (decentralized wireless IoT infrastructure) and cold-chain vaccine temperature monitors.


6. **Government Land Registry & Voting:**
* **Problem:** Forged property deeds, double-selling of land, and disputes over election auditability.
* **Solution:** Tokenizing land titles on a permissioned ledger guarantees an indisputable ownership chain.
* **Real-Time Example:** **Georgia (Bitfury Land Registry)** and **India's Maharashtra / Telangana blockchain land record pilots**.



---

### 5. Conclusion

Hence, we have surveyed the architectural differences between **Public, Private, Consortium, and Hybrid blockchains**, compared their trade-offs across decentralization, speed, and privacy, and analyzed their real-time deployment across supply chain, finance, identity, healthcare, IoT, and governance.

---

### 6. Expected Viva Questions & Answers

1. **What is the core difference between a Public and a Private Blockchain?**
* A **Public Blockchain** (e.g., Bitcoin, Ethereum) is **permissionless**—anyone can join, read transactions, and validate blocks. A **Private Blockchain** (e.g., Hyperledger Fabric) is **permissioned** and governed by a single organization that controls who can access the network and validate transactions.


2. **When should an enterprise choose a Consortium Blockchain over a Public or Private one?**
* When **multiple competing or collaborating organizations** (e.g., 10 banks or shipping carriers) need a shared, tamper-proof ledger without trusting any single company to own the database, while still keeping business data private from the public internet.


3. **What is the "Blockchain Trilemma"?**
* Coined by Vitalik Buterin, it states that a blockchain can typically optimize only two of three properties simultaneously: **Decentralization**, **Security**, and **Scalability**. Public blockchains prioritize decentralization and security at the cost of scalability, whereas private/consortium blockchains sacrifice decentralization to achieve high scalability.


4. **Why is a Blockchain called "Immutable"?**
* Every block contains the cryptographic hash of the previous block. If an attacker alters even a single character in an older block, its hash changes completely, breaking the hash link to every subsequent block—which is immediately rejected by all honest nodes.


5. **What is a "Double-Spending" problem, and how does Blockchain prevent it?**
* Double-spending is the risk that a digital currency unit is spent more than once. Blockchain prevents it by timestamping transactions in chronological blocks and requiring network-wide consensus before confirming ownership transfer.


6. **Give one real-time example each for Public, Private, and Consortium blockchains.**
* **Public:** Bitcoin / Ethereum
* **Private:** Hyperledger Fabric (single-company supply chain/HR ledger)
* **Consortium:** R3 Corda (inter-bank financial settlement) or IBM Food Trust
