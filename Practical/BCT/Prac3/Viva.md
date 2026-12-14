### Viva Questions & Answers: Solidity Smart Contract (Banking System)

#### **1. What is a Smart Contract?**

A **Smart Contract** is a self-executing, immutable program stored on a blockchain that automatically enforces the rules and terms of an agreement when predetermined conditions are met—eliminating the need for a centralized intermediary (like a traditional bank).

#### **2. What is Solidity, and how does it execute on Ethereum?**

* **Solidity** is an object-oriented, statically typed programming language designed for writing smart contracts on Ethereum and EVM-compatible blockchains.
* When compiled, Solidity source code translates into **EVM Bytecode** (executed by every node's **Ethereum Virtual Machine**) and an **ABI (Application Binary Interface)** (a JSON file that tells frontends/Remix how to call the contract's functions).

#### **3. Explain `mapping` in Solidity. How is it different from a standard hash table?**

* **`mapping(address => uint)`** stores key-value pairs directly in the contract's permanent blockchain storage.
* Unlike standard hash tables in Python/C++, Solidity mappings **cannot be iterated over**, have **no `.length` property**, and every possible key exists by default with a zero-initialized value (`0` for `uint`, `false` for `bool`).

#### **4. What are the visibility specifiers (`public`, `private`, `internal`, `external`) in Solidity?**

* **`public`:** Accessible from anywhere (externally by users/Remix and internally by the contract itself). For state variables, Solidity automatically generates a getter function.
* **`external`:** Can only be called from outside the contract (more gas-efficient for large array/string inputs).
* **`internal`:** Accessible only within the current contract and derived (child) contracts (default for state variables).
* **`private`:** Accessible only within the exact contract where it is defined *(note: data on the blockchain is still publicly readable on-chain; `private` only restricts code access)*.

#### **5. Explain the difference between `view`, `pure`, and `payable` function modifiers.**

* **`view`:** Reads state variables from the blockchain without modifying them (e.g., `user_balance()`). Costs **zero gas** when called externally.
* **`pure`:** Neither reads nor modifies blockchain state—relies solely on passed parameters (e.g., `add(uint a, uint b)`). Also costs **zero gas** externally.
* **`payable`:** Enables a function or address to **receive Ether** (`msg.value`). Without `payable`, any transaction sending Ether to that function automatically reverts.

#### **6. What are `msg.sender` and `msg.value`?**

* **`msg.sender`:** Global variable representing the Ethereum `address` of the account (or contract) that initiated the current function call.
* **`msg.value`:** Global variable representing the amount of Ether (in **Wei**, where $1\text{ ETH} = 10^{18}\text{ Wei}$) attached to the transaction.

#### **7. What is the difference between `require()`, `assert()`, and `revert()`?**

* **`require(condition, "message")`:** Used for input validation and checking preconditions (e.g., `user_account[msg.sender] >= amount`). If false, it reverts all state changes and **refunds remaining unspent gas**.
* **`revert("message")`:** Explicitly aborts execution and reverts state changes (useful inside complex `if/else` blocks).
* **`assert(condition)`:** Used to check internal invariants/bugs that should never be false.

#### **8. Why do we subtract the user's balance *before* calling `msg.sender.transfer(amount)` in `withdraw()`?**

This follows the **Checks-Effects-Interactions** security pattern:

1. **Checks:** Verify `require(...)` conditions.
2. **Effects:** Update state variables (`user_account[msg.sender] -= amount`).
3. **Interactions:** Send Ether externally (`msg.sender.transfer(amount)`).
Updating the balance *before* transferring Ether prevents **Reentrancy Attacks**, where a malicious contract repeatedly calls `withdraw()` before its balance is updated.

#### **9. What is the difference between `storage`, `memory`, and `calldata` in Solidity?**

* **`storage`:** Permanent, persistent data saved on the blockchain (state variables like `user_account`). Expensive in gas.
* **`memory`:** Temporary, mutable data that exists only during a single function execution (e.g., `returns (string memory)`).
* **`calldata`:** Read-only, non-persistent location where external function arguments are stored (cheapest gas option for inputs).

#### **10. Why did we have to change `msg.sender.transfer(amount)` when upgrading from Solidity `0.6.0` to `0.8.0`?**

Starting in **Solidity `0.8.0**`, `msg.sender` is typed as a regular non-payable `address` by default for safety. To send Ether back to the caller in `0.8.0+`, you must explicitly cast it using `payable(msg.sender).transfer(amount)`.
