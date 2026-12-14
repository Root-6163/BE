### Viva Questions & Answers: Solidity Student Management Smart Contract (Assignment 4)

#### **1. What is a `struct` in Solidity, and why did we use it in this contract?**

* A **`struct`** (structure) is a user-defined composite data type that groups multiple related variables of different types under a single name.
* In this program, `struct Student` bundles `int stud_id`, `string name`, and `string department` together so each student's complete profile can be stored as a single cohesive unit inside an array.

#### **2. What is the difference between Fixed-Size Arrays and Dynamic Arrays in Solidity?**

* **Fixed-size array (e.g., `uint[10] ids`):** Its capacity is fixed at compile time (`10` elements) and cannot be resized; methods like `.push()` and `.pop()` are unavailable.
* **Dynamic array (e.g., `Student[] Students`):** Its size grows or shrinks dynamically at runtime in blockchain storage using `.push()` (adds to the end) and `.pop()` (removes from the end).

#### **3. What is a `fallback` function in Solidity, and when is it triggered?**

* A **`fallback`** function is a special, unnamed `external` function (at most one per contract) with no parameters and no return values.
* It is automatically invoked when:
1. A caller sends a transaction with a **function selector/signature that does not match** any existing function in the contract, OR
2. Plain Ether is sent to the contract when no `receive()` function is defined.



#### **4. How does `receive()` differ from `fallback()` in Solidity (`0.6.0+`)?**

* **`receive() external payable`:** Triggered *only* when plain Ether is transferred to the contract with **empty calldata** (`msg.data == ""`).
* **`fallback() external payable`:** Triggered when `msg.data` is **non-empty** (unknown function signature/bytes) or when `receive()` is absent during an Ether transfer.

#### **5. Why did we write `string memory name` instead of just `string name` in `add_stud()`?**

* Primitive types like `int`, `uint`, `bool`, and `address` are **value types** stored directly on the EVM stack, so they don't need a data location keyword.
* `string`, `bytes`, `struct`, and arrays are **reference types**. Solidity requires you to explicitly specify whether they reside in `memory` (temporary RAM during execution), `calldata` (read-only external input), or `storage` (permanent blockchain state).

#### **6. Why does `getStudent()` cost `0` gas when clicked in Remix, whereas `add_stud()` costs gas?**

* **`getStudent()`** is declared `view` (read-only). When called externally from Remix, it executes locally on a single Ethereum node without broadcasting a transaction or altering state, costing **0 gas**.
* **`add_stud()`** modifies blockchain state (`Students.push(stud)`), requiring network validation and permanent storage (`SSTORE`), which consumes gas.

#### **7. Why does the first `add_stud()` call consume more gas than the second `add_stud()` call?**

* In the Ethereum Virtual Machine (EVM), changing a storage slot from **zero to non-zero** (such as incrementing `Students.length` from `0` to `1`) costs **`20,000` gas**.
* Updating an already **non-zero** storage slot (incrementing `Students.length` from `1` to `2`) costs only **`5,000` gas**—making subsequent `.push()` calls cheaper.

#### **8. What is the difference between `Transaction Cost` and `Execution Cost` in Remix IDE?**

* **Execution Cost:** Gas consumed solely by executing the smart contract's EVM opcodes (loops, comparisons, `SSTORE`, `SLOAD`).
* **Transaction Cost:** `Execution Cost` **plus** the fixed base transaction fee (`21,000` gas) and the gas charged for every byte of input calldata sent with the transaction.

#### **9. What is a limitation of searching an array with a `for` loop (`getStudent`) on a live blockchain?**

* As the `Students` array grows to thousands of records, iterating through every element in a `for` loop requires more computational steps (`SLOAD` operations). If called inside a state-changing transaction on a huge array, it could exceed the **Block Gas Limit** and revert. In production dApps, a `mapping(int => Student)` is often paired with an array for instant $O(1)$ lookup.

#### **10. Why do we declare `fallback` and `receive` as `external` rather than `public`?**

* Because `fallback` and `receive` are designed exclusively to be triggered by incoming external transactions or message calls from outside the contract—they are never meant to be called internally as normal functions inside the contract's own logic.
