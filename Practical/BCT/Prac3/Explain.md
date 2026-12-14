This smart contract implements a **decentralized banking system** on the Ethereum blockchain. Instead of relying on a traditional bank database to track balances, it uses permanent blockchain storage so users can register accounts, deposit Ether, transfer funds, and withdraw money transparently.

---

### 1. Contract Header & State Variables

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.6.0;

contract banking {
    mapping(address => uint) public user_account;
    mapping(address => bool) public user_exists;

```

* **`// SPDX-License-Identifier: MIT`**: Specifies the open-source license for the smart contract (required by Solidity compilers to avoid warnings).
* **`pragma solidity ^0.6.0;`**: Declares the Solidity compiler version (`0.6.x`) compatible with this syntax.
* **`mapping(address => uint) public user_account;`**: A key-value lookup table stored on the blockchain that links every customer's 20-byte Ethereum wallet `address` to their deposited balance in **Wei** ($1\text{ ETH} = 10^{18}\text{ Wei}$).
* **`mapping(address => bool) public user_exists;`**: Tracks whether a given wallet `address` has opened a bank account (`true`) or not (`false`).
* **`public` keyword**: Automatically creates read-only getter buttons (`user_account` and `user_exists`) in Remix IDE so you can inspect any address's status or balance.

---

### 2. Creating an Account (`create_account`)

```solidity
function create_account() public payable returns (string memory) {
    require(user_exists[msg.sender] == false, "Account already created");
    if (msg.value == 0) {
        user_account[msg.sender] = 0;
        user_exists[msg.sender] = true;
        return "Account created";
    }
    user_account[msg.sender] = msg.value;
    user_exists[msg.sender] = true;
    return "Account created";
}

```

* **`msg.sender`**: The Ethereum address of whoever clicked `create_account`.
* **`require(user_exists[msg.sender] == false, ...)`**: Prevents the same wallet from creating duplicate accounts. If they already have one, the transaction immediately reverts.
* **`payable` & `msg.value**`: Allows the user to optionally send an initial Ether deposit (`msg.value`) at the exact moment they open their account. If `msg.value` is `0`, the balance starts at `0`; otherwise, it starts with `msg.value`.

---

### 3. Depositing Ether (`deposit`)

```solidity
function deposit() public payable returns (string memory) {
    require(user_exists[msg.sender] == true, "Account not created");
    require(msg.value > 0, "Value for deposit is Zero");
    user_account[msg.sender] = user_account[msg.sender] + msg.value;
    return "Deposited Successfully";
}

```

* **`payable`**: Mandatory keyword allowing the smart contract's internal vault to receive and hold Ether sent in the `VALUE` box in Remix.
* **Validation checks (`require`)**: Ensures the caller has already registered an account and is sending more than `0` Wei.
* **Ledger update**: Adds `msg.value` to the caller's existing balance in `user_account`.

---

### 4. Withdrawing Ether (`withdraw`)

```solidity
function withdraw(uint amount) public payable returns (string memory) {
    require(user_exists[msg.sender] == true, "Account not created");
    require(amount > 0, "Amount should be more than zero");
    require(user_account[msg.sender] >= amount, "Insufficient Balance");
    user_account[msg.sender] = user_account[msg.sender] - amount;
    msg.sender.transfer(amount);
    return "Withdrawal Successful";
}

```

* **Balance check**: Confirms the user has enough deposited funds (`user_account[msg.sender] >= amount`).
* **Checks-Effects-Interactions pattern**: Notice that `user_account[msg.sender]` is reduced **before** sending Ether (`msg.sender.transfer(amount)`). Deducting the balance first protects the contract against **reentrancy attacks**.
* **`msg.sender.transfer(amount)`**: Moves real Ether out of the smart contract's vault back into the caller's personal Ethereum wallet.

---

### 5. Internal Ledger Transfer vs. External Wallet Send (`transfer` vs. `send_amt`)

```solidity
function transfer(address payable userAddress, uint amount) public returns (string memory) {
    require(user_exists[msg.sender] == true, "Account is not created");
    require(user_exists[userAddress] == true, "Transfer account does not exist");
    require(amount > 0, "Amount should be more than zero");
    require(user_account[msg.sender] >= amount, "Insufficient balance in Bank account");
    user_account[msg.sender] = user_account[msg.sender] - amount;
    user_account[userAddress] = user_account[userAddress] + amount;
    return "Transfer Successful";
}

```

* **`transfer()` (Bank-to-Bank Internal Transfer)**:
* Both sender (`msg.sender`) and recipient (`userAddress`) must have registered bank accounts (`user_exists == true`).
* Simply subtracts `amount` from the sender's entry in `user_account` and adds it to the receiver's entry. The actual Ether stays safely locked inside the smart contract.



```solidity
function send_amt(address payable toAddress, uint256 amount) public payable returns (string memory) {
    require(user_exists[msg.sender] == true, "Account is not created");
    require(amount > 0, "Amount should be more than zero");
    require(user_account[msg.sender] >= amount, "Insufficient balance in Bank account");
    user_account[msg.sender] = user_account[msg.sender] - amount;
    toAddress.transfer(amount);
    return "Transfer Success";
}

```

* **`send_amt()` (Bank-to-External Wallet Payout)**:
* The recipient (`toAddress`) does **not** need a registered bank account.
* Deducts `amount` from the sender's bank ledger and physically sends Ether out of the contract directly to `toAddress`'s external wallet via `toAddress.transfer(amount)`.



---

### 6. Read-Only Helper Functions (`user_balance` & `account_exist`)

```solidity
function user_balance() public view returns (uint) {
    return user_account[msg.sender];
}

function account_exist() public view returns (bool) {
    return user_exists[msg.sender];
}

```

* **`view` modifier**: Indicates these functions only **read** blockchain state and never modify data.
* **Zero Gas Cost**: Calling `user_balance()` or `account_exist()` in Remix executes locally on the node and consumes **0 gas**.
