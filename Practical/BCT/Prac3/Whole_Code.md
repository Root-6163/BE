### Quick Answers to Your Questions

1. **What is the file extension for this code?**
* **`.sol`** (for example: `Banking.sol`). Every Solidity smart contract file ends with `.sol`.


2. **Where should I write the code to create the contract?**
* Directly inside the **Remix IDE** code editor (in the left **File Explorer** panel → click the **"Create New File"** icon → type `Banking.sol` → paste your code into the center editor window).


3. **What tools are used—normal terminal or browser?**
* **Only a Web Browser** (Google Chrome, Brave, Edge, or Firefox). You **do not** need a terminal, Python, VS Code, or any local software installation—Remix IDE runs completely in your browser at `[https://remix.ethereum.org](https://remix.ethereum.org)` and includes a built-in simulated Ethereum blockchain (**Remix VM**).



---

### Complete Step-by-Step Practical Execution Guide

Follow these exact steps during your lab practical exam from start to finish:

#### **Step 1: Open Remix IDE in Your Browser**

1. Open Chrome/Brave and go to **`[https://remix.ethereum.org](https://remix.ethereum.org)`**.
2. Wait a few seconds for the workspace to load. On the far left edge, you will see a vertical icon bar with four main icons:
* **File Explorer** (top icon — folders/files)
* **Search** (magnifying glass)
* **Solidity Compiler** (Solidity logo with an `S`)
* **Deploy & Run Transactions** (Ethereum logo with an arrow)



#### **Step 2: Create the `.sol` File and Paste the Code**

1. Click the **File Explorer** icon (top-left).
2. Under the `contracts` folder (or root workspace), click the **Create New File** icon (the tiny page with a `+` symbol).
3. Name the file **`Banking.sol`** and press `Enter`.
4. Paste the smart contract code into the center editor:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract banking {
    mapping(address => uint) public user_account;
    mapping(address => bool) public user_exists;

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

    function deposit() public payable returns (string memory) {
        require(user_exists[msg.sender] == true, "Account not created");
        require(msg.value > 0, "Value for deposit is Zero");
        user_account[msg.sender] = user_account[msg.sender] + msg.value;
        return "Deposited Successfully";
    }

    function withdraw(uint amount) public payable returns (string memory) {
        require(user_exists[msg.sender] == true, "Account not created");
        require(amount > 0, "Amount should be more than zero");
        require(user_account[msg.sender] >= amount, "Insufficient Balance");
        user_account[msg.sender] = user_account[msg.sender] - amount;
        payable(msg.sender).transfer(amount);
        return "Withdrawal Successful";
    }

    function transfer(address payable userAddress, uint amount) public returns (string memory) {
        require(user_exists[msg.sender] == true, "Account is not created");
        require(user_exists[userAddress] == true, "Transfer account does not exist");
        require(amount > 0, "Amount should be more than zero");
        require(user_account[msg.sender] >= amount, "Insufficient balance in Bank account");
        user_account[msg.sender] = user_account[msg.sender] - amount;
        user_account[userAddress] = user_account[userAddress] + amount;
        return "Transfer Successful";
    }

    function send_amt(address payable toAddress, uint256 amount) public payable returns (string memory) {
        require(user_exists[msg.sender] == true, "Account is not created");
        require(amount > 0, "Amount should be more than zero");
        require(user_account[msg.sender] >= amount, "Insufficient balance in Bank account");
        user_account[msg.sender] = user_account[msg.sender] - amount;
        toAddress.transfer(amount);
        return "Transfer Success";
    }

    function user_balance() public view returns (uint) {
        return user_account[msg.sender];
    }

    function account_exist() public view returns (bool) {
        return user_exists[msg.sender];
    }
}

```

*(Note: If you use the exact manual code with `pragma solidity ^0.6;`, make sure you select compiler `0.6.12` in Step 3. The `^0.8.0` code above works immediately with Remix's default compiler).*

#### **Step 3: Compile the Smart Contract**

1. Click the **Solidity Compiler** icon (3rd icon down on the left bar).
2. Ensure the **Compiler** dropdown matches your `pragma` version (e.g., `0.8.26` for `^0.8.0`, or `0.6.12` for `^0.6.0`).
3. Click the blue **Compile Banking.sol** button (or press `Ctrl + S`).
4. Verify a **green checkmark** appears on the Compiler icon—this means there are zero syntax errors.

#### **Step 4: Deploy the Smart Contract**

1. Click the **Deploy & Run Transactions** icon (4th icon down on the left bar).
2. Check these top settings:
* **ENVIRONMENT:** Keep it on **Remix VM (Cancun)** (or any Remix VM option—this gives you 10 fake test accounts preloaded with `100 ETH` each).
* **ACCOUNT:** Shows your active wallet address (e.g., `0x5B38...eddC4 (100 ether)`).
* **VALUE:** `0` `Wei`.


3. Click the orange **Deploy** button.
4. Look at the **bottom terminal console**: you will see a green checkmark confirming the deployment transaction.
5. Scroll down on the left panel under **Deployed Contracts** and click the small arrow (`>`) next to **`BANKING AT 0X...`** to open all your interactive buttons:
* **Orange buttons** (modify blockchain state & cost gas): `create_account`, `transfer`
* **Red buttons** (`payable` — accept Ether): `deposit`, `send_amt`, `withdraw`
* **Blue buttons** (`view` — read-only, free): `account_exist`, `user_account`, `user_balance`, `user_exists`



---

#### **Step 5: Execute & Test All Banking Operations (Demo Sequence)**

Run these actions in order to show every feature to your examiner:

1. **Create Account 1:**
* Keep `ACCOUNT` on the 1st address (`0x5B38...`).
* Click **`create_account`**.
* Click the blue **`account_exist`** button → shows `bool: true`.


2. **Deposit 5 Ether into Account 1:**
* Scroll up to the **VALUE** input box (near the top of the Deploy panel).
* Type **`5`** and change the unit dropdown right next to it from `Wei` to **`Ether`**.
* Scroll back down and click the red **`deposit`** button.
* Click the blue **`user_balance`** button → shows `5000000000000000000` (which is $5 \times 10^{18}\text{ Wei} = 5\text{ ETH}$). Notice your top `ACCOUNT` wallet balance dropped from `100 ETH` to `~95 ETH`.


3. **Create Account 2 (for testing transfers):**
* Scroll up to **ACCOUNT**, click the dropdown, and select the **2nd account** (`0xAb84...`). Copy its address using the copy icon next to the dropdown.
* Click **`create_account`** so Account 2 is registered in the bank.


4. **Transfer 2 Ether from Account 1 to Account 2 (Internal Bank Transfer):**
* Switch **ACCOUNT** back to the **1st account** (`0x5B38...`).
* Click the little downward arrow next to **`transfer`** to expand its two inputs:
* `userAddress`: Paste Account 2's address (`0xAb84...`).
* `amount`: Enter `2000000000000000000` (`2` followed by 18 zeros = `2 ETH` in Wei).


* Click **transact**.
* Click **`user_balance`** → shows `3000000000000000000` (`3 ETH` remaining). If you switch to Account 2 and click **`user_balance`**, it shows `2000000000000000000` (`2 ETH`).


5. **Withdraw 1 Ether back to Wallet:**
* Stay on Account 1 (`0x5B38...`).
* Expand **`withdraw`**, enter `1000000000000000000` (`1 ETH` in Wei), and click **transact**.
* Click **`user_balance`** → drops to `2000000000000000000` (`2 ETH`), and your top wallet balance increases by `1 ETH`.
